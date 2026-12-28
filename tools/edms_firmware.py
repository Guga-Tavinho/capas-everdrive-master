"""Firmware do EverDrive Master System: acha a versao publicada nas releases do
repositorio do projeto (arquivo MSOS.mso anexado a uma release), baixa e copia
para o cartao.

Vale a release publicada mais recente que tenha o MSOS.mso (rascunhos e
pre-releases nao contam). O programa tambem traz uma copia da firmware (pasta
Firmware do repositorio), usada sem internet ou quando ela e mais nova.

O MSOS.mso vai para a raiz do cartao. Os arquivos de DATA_FILES vao para a pasta
SAVE, que a firmware le: save-states.dat (cores de cada jogo no load state) e
cheats-jogos.dat (lista de cheats). Os saves dos jogos (.srm) nao sao tocados.

A atualizacao de verdade e feita no proprio EverDrive: abra o MSOS.mso no menu
do cartucho e escolha atualizar o sistema.
"""

from __future__ import annotations

import ctypes
import hashlib
import json
import os
import re
import shutil
import sys
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Callable

from edms_online import USER_AGENT, OnlineError

REPO = "Guga-Tavinho/capas-everdrive-master"
FILE_NAME = "MSOS.mso"
SAVE_DIR = "SAVE"
DATA_FILES = ("save-states.dat", "cheats-jogos.dat")  # na pasta SAVE
# A copia que vem no programa. Mude as duas linhas ao trocar os arquivos da pasta Firmware.
BUNDLED_VERSION = "2.4"
BUNDLED_DATE = "2026-12-28"
PAGE_URL = f"https://github.com/{REPO}"
RELEASES_URL = f"https://github.com/{REPO}/releases"
API_URL = f"https://api.github.com/repos/{REPO}/releases?per_page=50"
CACHE_FILE = "firmware-release.json"
TIMEOUT = 25
MAX_SIZE = 4 * 1024 * 1024


@dataclass
class DataFile:
    """Arquivo da pasta SAVE que acompanha a firmware."""

    file: str
    size: int
    sha256: str
    url: str
    asset_id: int = 0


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
    data: list[DataFile] = field(default_factory=list)  # arquivos da pasta SAVE

    @property
    def day(self) -> str:
        return self.date[:10]

    @property
    def files(self) -> list[Firmware | DataFile]:
        return [self, *self.data]

    @property
    def names(self) -> str:
        return ", ".join([self.file] + [f"{SAVE_DIR}\\{d.file}" for d in self.data])

    @property
    def total_size(self) -> int:
        return sum(f.size for f in self.files)

    @property
    def version(self) -> tuple[int, ...]:
        """(2, 4) para a release "Firmware-2.4"; () se nao tiver numero."""
        m = re.search(r"\d+(?:\.\d+)+", self.tag) or re.search(r"\d+(?:\.\d+)+", self.release)
        return tuple(int(n) for n in m.group().split(".")) if m else ()


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read()


def _digest(asset: dict) -> str:
    digest = asset.get("digest") or ""
    return digest.split(":", 1)[1].lower() if digest.startswith("sha256:") else ""


def _data_files(assets: list[dict]) -> list[DataFile]:
    found = {(a.get("name") or "").lower(): a for a in assets if a.get("state", "uploaded") == "uploaded"}
    return [
        DataFile(file=name, size=int(a.get("size") or 0), sha256=_digest(a), url=a.get("browser_download_url") or "", asset_id=int(a.get("id") or 0))
        for name in DATA_FILES
        if (a := found.get(name)) is not None
    ]


def pick_release(releases: list[dict]) -> Firmware | None:
    """A release publicada mais recente que tem o MSOS.mso anexado."""
    published = [r for r in releases if not r.get("draft") and not r.get("prerelease")]
    published.sort(key=lambda r: r.get("published_at") or r.get("created_at") or "", reverse=True)
    for r in published:
        for a in r.get("assets") or []:
            if (a.get("name") or "").lower() == FILE_NAME.lower() and a.get("state", "uploaded") == "uploaded":
                return Firmware(
                    file=a.get("name") or FILE_NAME,
                    size=int(a.get("size") or 0),
                    sha256=_digest(a),
                    url=a.get("browser_download_url") or "",
                    date=a.get("updated_at") or r.get("published_at") or "",
                    release=r.get("name") or r.get("tag_name") or "",
                    tag=r.get("tag_name") or "",
                    page=r.get("html_url") or RELEASES_URL,
                    asset_id=int(a.get("id") or 0),
                    data=_data_files(r.get("assets") or []),
                )
    return None


def _bundled_dir() -> Path:
    base = getattr(sys, "_MEIPASS", None)
    return Path(base) / "firmware" if base else Path(__file__).resolve().parent.parent / "Firmware"


def _bundled_path(name: str) -> Path:
    return _bundled_dir() / (name if name == FILE_NAME else f"{SAVE_DIR}/{name}")


def bundled_firmware() -> Firmware | None:
    """A firmware que vem no programa, ou None se faltar algum arquivo."""
    try:
        content = {name: _bundled_path(name).read_bytes() for name in (FILE_NAME, *DATA_FILES)}
    except OSError:
        return None
    main = content[FILE_NAME]
    return Firmware(
        file=FILE_NAME, size=len(main), sha256=sha256(main), url="", date=BUNDLED_DATE,
        release=f"Firmware {BUNDLED_VERSION}", tag=f"Firmware-{BUNDLED_VERSION}", page=RELEASES_URL,
        data=[DataFile(file=n, size=len(content[n]), sha256=sha256(content[n]), url="") for n in DATA_FILES],
    )


def _older(fw: Firmware, other: Firmware) -> bool:
    if fw.version and other.version:
        return fw.version < other.version
    return fw.day < other.day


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
    """Versao mais nova. Retorna (firmware, origem: "github", "cache" ou "bundled")."""
    cache_file = cache_dir / CACHE_FILE
    bundled = bundled_firmware()
    try:
        fw = _from_github()
    except OnlineError as exc:
        try:
            saved = json.loads(cache_file.read_text(encoding="utf-8"))
            saved["data"] = [DataFile(**d) for d in saved.get("data") or []]
            fw = Firmware(**saved)
        except (OSError, ValueError, TypeError, AttributeError):
            fw = None
        if bundled is not None and (fw is None or not _older(bundled, fw)):
            return bundled, "bundled"
        if fw is None:
            raise exc from None
        return fw, "cache"
    try:
        cache_dir.mkdir(parents=True, exist_ok=True)
        cache_file.write_text(json.dumps(asdict(fw), ensure_ascii=False, indent=1), encoding="utf-8")
    except OSError:
        pass
    if bundled is not None and _older(fw, bundled):
        return bundled, "bundled"
    return fw, "github"


def _matches(fw: Firmware | DataFile, data: bytes) -> bool:
    if not data or len(data) > MAX_SIZE:
        return False
    if fw.sha256:
        return sha256(data) == fw.sha256
    return not fw.size or len(data) == fw.size


def _cache_target(fw: Firmware | DataFile, cache_dir: Path) -> Path:
    key = fw.sha256[:12] or f"asset-{fw.asset_id}" or "latest"
    name = next((n for n in DATA_FILES if n == fw.file.lower()), FILE_NAME)
    return cache_dir / "firmware" / key / name


def cached_path(fw: Firmware | DataFile, cache_dir: Path) -> Path | None:
    """O arquivo ja baixado, ou o que vem no programa quando e o mesmo."""
    target = _cache_target(fw, cache_dir)
    for path in (_bundled_path(target.name), target):
        try:
            if path.is_file() and _matches(fw, path.read_bytes()) and (fw.sha256 or path == target):
                return path
        except OSError:
            pass
    return None


def download(fw: Firmware, cache_dir: Path, progress: Callable[[int, int], None] | None = None) -> list[Path]:
    """Baixa os arquivos da release para o cache local e confere se sao os publicados.

    Retorna os caminhos na ordem de fw.files (o MSOS.mso primeiro)."""
    total, paths, before = fw.total_size, [], 0
    for item in fw.files:
        step = (lambda done, _total, start=before: progress(start + done, total)) if progress else None
        paths.append(_download_file(item, cache_dir, step))
        before += item.size
    return paths


def _download_file(fw: Firmware | DataFile, cache_dir: Path, progress: Callable[[int, int], None] | None = None) -> Path:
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


def card_root(path: Path) -> Path:
    """A raiz do cartao: num drive removivel, a raiz do drive, mesmo que a pasta escolhida seja outra.

    A firmware so procura a pasta SAVE na raiz."""
    try:
        anchor = path.resolve().anchor
        if anchor and ctypes.windll.kernel32.GetDriveTypeW(anchor) == 2:
            return Path(anchor)
    except (AttributeError, OSError):
        pass
    return path


def _find(folder: Path, name: str, want_dir: bool = False) -> Path | None:
    try:
        for e in os.scandir(folder):
            if e.name.lower() == name.lower() and (e.is_dir() if want_dir else e.is_file()):
                return Path(e.path)
    except OSError:
        pass
    return None


def find_on_card(sd_root: Path, name: str = FILE_NAME) -> Path | None:
    if name == FILE_NAME:
        return _find(sd_root, name)
    save = _find(sd_root, SAVE_DIR, want_dir=True)
    return _find(save, name) if save else None


def _same(item: Firmware | DataFile, dest: Path | None) -> bool:
    try:  # sem hash publicado, compara o tamanho
        return dest is not None and (not item.size or dest.stat().st_size == item.size) and _matches(item, dest.read_bytes())
    except OSError:
        return False


def card_status(fw: Firmware, sd_root: Path) -> str:
    """"missing" (nao esta no cartao), "same" (tudo igual), "different" (outro MSOS.mso)
    ou "data" (o MSOS.mso e este, mas falta ou difere algum arquivo da pasta SAVE)."""
    dest = find_on_card(sd_root)
    if dest is None:
        return "missing"
    if not _same(fw, dest):
        return "different"
    return "same" if all(_same(d, find_on_card(sd_root, d.file)) for d in fw.data) else "data"


def _copy(data: bytes, dest: Path) -> None:
    """Grava num arquivo temporario, troca e confere."""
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


def install(fw: Firmware, local: list[Path], sd_root: Path, backup_root: Path | None = None) -> dict:
    """Copia os arquivos da pasta SAVE e, por ultimo, o MSOS.mso para a raiz do cartao.

    Um arquivo da pasta SAVE diferente (por exemplo, uma lista de cheats feita pelo dono do cartao)
    vai antes para backup_root."""
    if not sd_root.is_dir():
        raise OSError(f"{sd_root}")
    content = {item.file: path.read_bytes() for item, path in zip(fw.files, local, strict=True)}
    result: dict = {"path": find_on_card(sd_root) or (sd_root / FILE_NAME), "sha256": sha256(content[fw.file]), "status": "same", "backup": None}
    if fw.data:
        save = _find(sd_root, SAVE_DIR, want_dir=True)
        if save is None:
            save = sd_root / SAVE_DIR
            save.mkdir()
        for d in fw.data:
            dest = _find(save, d.file) or save / d.file
            old = dest.read_bytes() if dest.is_file() else None
            if old == content[d.file]:
                continue
            if old and backup_root is not None:
                if result["backup"] is None:
                    result["backup"] = backup_root / datetime.now().strftime("firmware-%Y%m%d-%H%M%S")
                result["backup"].mkdir(parents=True, exist_ok=True)
                shutil.copy2(dest, result["backup"] / d.file)
            _copy(content[d.file], dest)
            result["status"] = "new"
    dest = result["path"]
    replaced = dest.is_file()
    if not replaced or dest.read_bytes() != content[fw.file]:
        _copy(content[fw.file], dest)
        result["status"] = "replaced" if replaced else "new"
    return result


__all__ = ["DATA_FILES", "FILE_NAME", "Firmware", "PAGE_URL", "RELEASES_URL", "SAVE_DIR", "bundled_firmware", "card_root", "card_status", "cached_path", "download", "fetch_firmware", "install", "pick_release"]
