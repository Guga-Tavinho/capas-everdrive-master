"""Firmware de capas do EverDrive Master System: acha a versao publicada nas
releases do repositorio do projeto (arquivo MSOS.mso anexado a uma release),
baixa e copia para a raiz do cartao.

Vale a release publicada mais recente que tenha o MSOS.mso (rascunhos e
pre-releases nao contam). A atualizacao de verdade e feita no proprio EverDrive:
abra o MSOS.mso no menu do cartucho e escolha atualizar o sistema.
"""

from __future__ import annotations

import hashlib
import json
import os
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable

from edms_online import USER_AGENT, OnlineError

REPO = "Guga-Tavinho/capas-everdrive-master"
FILE_NAME = "MSOS.mso"
PAGE_URL = f"https://github.com/{REPO}"
RELEASES_URL = f"https://github.com/{REPO}/releases"
API_URL = f"https://api.github.com/repos/{REPO}/releases?per_page=50"
CACHE_FILE = "firmware-release.json"
TIMEOUT = 25
MAX_SIZE = 4 * 1024 * 1024


@dataclass
class Firmware:
    file: str
    size: int
    sha256: str  # do GitHub ("digest" do arquivo); "" se a release nao informar
    url: str
    date: str  # ISO 8601 de quando o arquivo foi enviado
    release: str = ""  # titulo da release, ex.: "Firmware V 1.0"
    tag: str = ""
    page: str = ""  # pagina da release
    asset_id: int = 0

    @property
    def day(self) -> str:
        return self.date[:10]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read()


def pick_release(releases: list[dict]) -> Firmware | None:
    """A release publicada mais recente que tem o MSOS.mso anexado."""
    published = [r for r in releases if not r.get("draft") and not r.get("prerelease")]
    published.sort(key=lambda r: r.get("published_at") or r.get("created_at") or "", reverse=True)
    for r in published:
        for a in r.get("assets") or []:
            if (a.get("name") or "").lower() == FILE_NAME.lower() and a.get("state", "uploaded") == "uploaded":
                digest = a.get("digest") or ""
                return Firmware(
                    file=a.get("name") or FILE_NAME,
                    size=int(a.get("size") or 0),
                    sha256=digest.split(":", 1)[1].lower() if digest.startswith("sha256:") else "",
                    url=a.get("browser_download_url") or "",
                    date=a.get("updated_at") or r.get("published_at") or "",
                    release=r.get("name") or r.get("tag_name") or "",
                    tag=r.get("tag_name") or "",
                    page=r.get("html_url") or RELEASES_URL,
                    asset_id=int(a.get("id") or 0),
                )
    return None


def _from_github() -> Firmware:
    try:
        releases = json.loads(_get(API_URL))
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 429):
            raise OnlineError("online_rate") from exc
        raise OnlineError("online_net", str(exc)) from exc
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise OnlineError("online_net", str(exc)) from exc
    fw = pick_release(releases if isinstance(releases, list) else [])
    if fw is None or not fw.url:
        raise OnlineError("fw_none", RELEASES_URL)
    return fw


def fetch_firmware(cache_dir: Path) -> tuple[Firmware, str]:
    """Versao publicada. Retorna (firmware, origem: "github" ou "cache")."""
    cache_file = cache_dir / CACHE_FILE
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


def _matches(fw: Firmware, data: bytes) -> bool:
    if not data or len(data) > MAX_SIZE:
        return False
    if fw.sha256:
        return sha256(data) == fw.sha256
    return not fw.size or len(data) == fw.size


def _cache_target(fw: Firmware, cache_dir: Path) -> Path:
    key = fw.sha256[:12] or f"asset-{fw.asset_id}" or "latest"
    return cache_dir / "firmware" / key / FILE_NAME


def cached_path(fw: Firmware, cache_dir: Path) -> Path | None:
    target = _cache_target(fw, cache_dir)
    try:
        if target.is_file() and _matches(fw, target.read_bytes()):
            return target
    except OSError:
        pass
    return None


def download(fw: Firmware, cache_dir: Path, progress: Callable[[int, int], None] | None = None) -> Path:
    """Baixa o MSOS.mso da release para o cache local e confere se e o arquivo publicado."""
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
    if not _matches(fw, part.read_bytes()):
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
        data = dest.read_bytes()
    except OSError:
        return "different"
    return "same" if _matches(fw, data) else "different"  # sem hash publicado, compara o tamanho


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


__all__ = ["FILE_NAME", "Firmware", "PAGE_URL", "RELEASES_URL", "card_status", "cached_path", "download", "fetch_firmware", "install", "pick_release"]
