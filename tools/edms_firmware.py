"""Firmware de capas do EverDrive Master System: acha a versao publicada no
repositorio do projeto (Firmware/MSOS.mso), baixa e copia para a raiz do cartao.

A atualizacao de verdade e feita no proprio EverDrive: abra o MSOS.mso no
menu do cartucho e escolha atualizar o sistema.
"""

from __future__ import annotations

import hashlib
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable

from edms_online import USER_AGENT, OnlineError

REPO = "Guga-Tavinho/capas-everdrive-master"
BRANCH = "main"
REPO_PATH = "Firmware/MSOS.mso"
FILE_NAME = "MSOS.mso"
PAGE_URL = f"https://github.com/{REPO}"
RELEASES_URL = f"https://github.com/{REPO}/releases"
RAW_URL = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{REPO_PATH}"
TIMEOUT = 25
MAX_SIZE = 4 * 1024 * 1024


@dataclass
class Firmware:
    file: str
    size: int
    blob: str  # sha1 do git (identifica a versao)
    url: str
    date: str  # ISO 8601 do ultimo commit do arquivo
    message: str = ""

    @property
    def day(self) -> str:
        return self.date[:10]


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def _get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read()


def _from_github() -> Firmware:
    api = f"https://api.github.com/repos/{REPO}"
    try:
        info = json.loads(_get(f"{api}/contents/{urllib.parse.quote(REPO_PATH)}?ref={BRANCH}"))
        commits = json.loads(_get(f"{api}/commits?path={urllib.parse.quote(REPO_PATH)}&sha={BRANCH}&per_page=1"))
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 429):
            raise OnlineError("online_rate") from exc
        if exc.code == 404:
            raise OnlineError("fw_none", PAGE_URL) from exc
        raise OnlineError("online_net", str(exc)) from exc
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise OnlineError("online_net", str(exc)) from exc
    commit = commits[0] if commits else {}
    c = commit.get("commit", {})
    return Firmware(
        file=info.get("name") or FILE_NAME,
        size=int(info.get("size") or 0),
        blob=info.get("sha", ""),
        url=info.get("download_url") or RAW_URL,
        date=(c.get("committer") or c.get("author") or {}).get("date", ""),
        message=(c.get("message") or "").splitlines()[0] if c.get("message") else "",
    )


def fetch_firmware(cache_dir: Path) -> tuple[Firmware, str]:
    """Versao publicada. Retorna (firmware, origem: "github" ou "cache")."""
    cache_file = cache_dir / "firmware.json"
    try:
        fw = _from_github()
    except OnlineError as exc:
        try:
            return Firmware(**json.loads(cache_file.read_text(encoding="utf-8"))), "cache"
        except (OSError, ValueError, TypeError):
            raise exc from None
    try:
        cache_dir.mkdir(parents=True, exist_ok=True)
        cache_file.write_text(json.dumps(asdict(fw), ensure_ascii=False, indent=1), encoding="utf-8")
    except OSError:
        pass
    return fw, "github"


def _cache_target(fw: Firmware, cache_dir: Path) -> Path:
    return cache_dir / "firmware" / (fw.blob[:12] or "latest") / FILE_NAME


def cached_path(fw: Firmware, cache_dir: Path) -> Path | None:
    target = _cache_target(fw, cache_dir)
    if target.is_file() and (not fw.blob or git_blob_sha(target.read_bytes()) == fw.blob):
        return target
    return None


def download(fw: Firmware, cache_dir: Path, progress: Callable[[int, int], None] | None = None) -> Path:
    """Baixa o MSOS.mso para o cache local e confere se e a versao publicada."""
    cached = cached_path(fw, cache_dir)
    if cached is not None:
        return cached
    target = _cache_target(fw, cache_dir)
    target.parent.mkdir(parents=True, exist_ok=True)
    part = target.with_name(target.name + ".part")
    try:
        req = urllib.request.Request(fw.url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp, open(part, "wb") as fh:
            total = int(resp.headers.get("Content-Length") or fw.size or 0)
            done = 0
            while True:
                chunk = resp.read(16384)
                if not chunk:
                    break
                done += len(chunk)
                if done > MAX_SIZE:
                    raise OnlineError("fw_bad", fw.file)
                fh.write(chunk)
                if progress:
                    progress(done, total)
    except urllib.error.HTTPError as exc:
        part.unlink(missing_ok=True)
        if exc.code in (403, 429):
            raise OnlineError("online_rate") from exc
        raise OnlineError("online_net", f"{fw.file}: {exc}") from exc
    except (urllib.error.URLError, OSError) as exc:
        part.unlink(missing_ok=True)
        raise OnlineError("online_net", f"{fw.file}: {exc}") from exc
    except OnlineError:
        part.unlink(missing_ok=True)
        raise
    data = part.read_bytes()
    if not data or (fw.blob and git_blob_sha(data) != fw.blob):
        part.unlink(missing_ok=True)
        raise OnlineError("fw_bad", fw.file)
    part.replace(target)
    return target


def find_on_card(sd_root: Path) -> Path | None:
    try:
        for e in os.scandir(sd_root):
            if e.is_file() and e.name.lower() == FILE_NAME.lower():
                return Path(e.path)
    except OSError:
        pass
    return None


def card_status(fw: Firmware, sd_root: Path) -> str:
    """"missing" (nao esta no cartao), "same" (igual a publicada) ou "different"."""
    dest = find_on_card(sd_root)
    if dest is None:
        return "missing"
    try:
        return "same" if git_blob_sha(dest.read_bytes()) == fw.blob else "different"
    except OSError:
        return "different"


def install(local: Path, sd_root: Path) -> dict:
    """Copia o MSOS.mso para a raiz do cartao (arquivo temporario + troca) e confere."""
    if not sd_root.is_dir():
        raise OSError(f"{sd_root}")
    data = local.read_bytes()
    dest = find_on_card(sd_root) or (sd_root / FILE_NAME)
    replaced = dest.is_file()
    if replaced and dest.read_bytes() == data:
        return {"path": dest, "sha256": hashlib.sha256(data).hexdigest(), "status": "same"}
    tmp = dest.with_name(dest.name + ".tmp")
    try:
        with open(tmp, "wb") as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        os.replace(tmp, dest)
    finally:
        tmp.unlink(missing_ok=True)
    if dest.read_bytes() != data:
        raise OSError(f"{dest}: verificacao falhou")
    return {"path": dest, "sha256": hashlib.sha256(data).hexdigest(), "status": "replaced" if replaced else "new"}


__all__ = ["FILE_NAME", "Firmware", "PAGE_URL", "RELEASES_URL", "card_status", "cached_path", "download", "fetch_firmware", "install"]
