"""Capas online e locais: lista as capas disponiveis, acha a capa de cada jogo
pelo nome e baixa.

Fonte online: so a pasta "covers" do repositorio do projeto
(Guga-Tavinho/capas-everdrive-master), com as subpastas dela; aceita imagens e .cov.

A lista vem da API do GitHub; se o GitHub recusar (limite de 60 consultas por
hora sem login), usa o espelho do jsDelivr; sem internet, usa a ultima lista
salva neste computador.
"""

from __future__ import annotations

import json
import re
import shutil
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from PIL import Image

import ms_cov

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".gif", ".webp"}
COVER_EXTS = IMAGE_EXTS | {".cov"}
USER_AGENT = "EDMS-Cover-Tools"
TIMEOUT = 25

PROJECT_REPO = "Guga-Tavinho/capas-everdrive-master"
PROJECT_PAGE = f"https://github.com/{PROJECT_REPO}"


@dataclass(frozen=True)
class Source:
    code: str
    repo: str
    branch: str
    folder: str

    @property
    def page(self) -> str:
        return f"https://github.com/{self.repo}/tree/{self.branch}/{urllib.parse.quote(self.folder)}"

    @property
    def raw(self) -> str:
        return f"https://raw.githubusercontent.com/{self.repo}/{self.branch}/{urllib.parse.quote(self.folder)}/"


# As capas online vem so da pasta "covers" do repositorio do projeto (com subpastas,
# como "Master System" e "SG-1000").
SOURCES = [
    Source("project", PROJECT_REPO, "main", "covers"),
]
PAGE_URL = SOURCES[0].page


class OnlineError(Exception):
    """Erro com codigo de texto (traduzido pela interface)."""

    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code = code
        self.detail = detail


# ---------------------------------------------------------------------------
# Nomes


def normalize_key(text: str) -> str:
    text = text.replace("_", "'")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def title_key(text: str) -> str:
    """Titulo sem regiao, versao e marcas: "Lion King, The (UE) [!]" -> "lionkingthe"."""
    text = re.sub(r"\s*[\(\[][^\)\]]*[\)\]]", "", text)
    text = text.split("~", 1)[0].strip()
    # "The Lion King", "Lion King, The" e "Cyber Shinobi" x "Cyber Shinobi, The" viram a mesma chave
    text = re.sub(r"(?i)^the\s+|,\s*the$", "", text)
    return normalize_key(text)


# Codigos de regiao do GoodTools ("(UE)", "(JUE)") e nomes do No-Intro ("(USA, Europe)").
_REGION_CODES = {"U": "usa", "E": "europe", "J": "japan", "B": "brazil", "K": "korea", "W": "world", "A": "australia", "F": "france", "G": "germany", "S": "spain", "I": "italy"}


def tags(name: str) -> set[str]:
    out: set[str] = set()
    for group in re.findall(r"\(([^)]*)\)", name):
        parts = [t.strip().lower() for t in group.split(",") if t.strip()]
        if len(parts) == 1 and re.fullmatch(r"[UEJBKWAFGSI]{1,4}", group.strip()):
            out.update(_REGION_CODES[c] for c in group.strip())
            continue
        out.update(parts)
    return out


@dataclass
class OnlineCover:
    name: str  # "Ace of Aces (Europe, Brazil) (En).png"
    size: int
    source: str = "project"
    base: str = ""  # endereco da pasta (raw)
    page: str = ""
    folder: str = ""  # subpasta dentro da pasta de capas ("Master System")

    @property
    def title(self) -> str:
        return Path(self.name).stem

    @property
    def url(self) -> str:
        return self.base + urllib.parse.quote(self.name)

    @property
    def key(self) -> str:
        return normalize_key(self.title)

    @property
    def tkey(self) -> str:
        return title_key(self.title)

    @property
    def search(self) -> str:
        return " " + " ".join(re.findall(r"[a-z0-9]+", self.title.lower().replace("_", "'"))) + " "


def best_match(stem: str, covers: list[OnlineCover], variants: bool = True) -> OnlineCover | None:
    """Capa para o jogo: mesmo nome; senao o mesmo nome ignorando pontuacao;
    senao o mesmo titulo sem regiao/versao, preferindo a mesma regiao.
    Em empate, o .cov ja pronto do projeto ganha da imagem."""
    folded = stem.casefold()
    exact = [c for c in covers if c.title.casefold() == folded]
    if not exact:
        key = normalize_key(stem)
        exact = [c for c in covers if c.key == key]
    if exact:
        return min(exact, key=lambda c: (c.source != "project", Path(c.name).suffix.lower() != ".cov"))
    tkey = title_key(stem)
    if not tkey or not variants:
        return None
    rom_tags = tags(stem)
    best, best_score = None, -1
    for c in covers:
        if c.tkey != tkey:
            continue
        ctags = tags(c.title)
        score = 10 * len(ctags & rom_tags)
        if "brazil" in ctags:
            score += 3
        if "usa" in ctags:
            score += 2
        elif "europe" in ctags:
            score += 1
        if c.source == "project":
            score += 5
        if any(t.startswith(("beta", "proto", "demo", "sample")) for t in ctags):
            score -= 20
        if score > best_score or (score == best_score and best is not None and len(c.title) < len(best.title)):
            best, best_score = c, score
    return best


def matches_search(cover: OnlineCover, query: str) -> bool:
    words = re.findall(r"[a-z0-9]+", query.lower().replace("_", "'"))
    return all(w in cover.search or w in cover.key for w in words)


# ---------------------------------------------------------------------------
# Lista online


def _get(url: str, accept: str | None = None) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    if accept:
        req.add_header("Accept", accept)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read()


def _cover(src: Source, rel: str, size: int) -> OnlineCover:
    """Capa no caminho `rel`, relativo a pasta de capas ("Master System/Zillion (USA).png")."""
    sub, _, name = rel.rpartition("/")
    if not sub:
        return OnlineCover(name, size, src.code, src.raw, src.page)
    quoted = urllib.parse.quote(sub)
    return OnlineCover(name, size, src.code, src.raw + quoted + "/", src.page + "/" + quoted, sub)


def _from_github(src: Source) -> list[OnlineCover]:
    api = f"https://api.github.com/repos/{src.repo}"
    accept = "application/vnd.github+json"
    try:
        root = json.loads(_get(f"{api}/git/trees/{src.branch}", accept))
        sha = next((e["sha"] for e in root.get("tree", []) if e.get("type") == "tree" and e.get("path") == src.folder), None)
        if sha is None:
            return []
        tree = json.loads(_get(f"{api}/git/trees/{sha}?recursive=1", accept))
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 429):
            raise OnlineError("online_rate") from exc
        if exc.code in (404, 409):
            return []
        raise OnlineError("online_net", str(exc)) from exc
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise OnlineError("online_net", str(exc)) from exc
    return [_cover(src, e["path"], int(e.get("size") or 0)) for e in tree.get("tree", []) if e.get("type") == "blob"]


def _from_jsdelivr(src: Source) -> list[OnlineCover]:
    try:
        data = json.loads(_get(f"https://data.jsdelivr.com/v1/packages/gh/{src.repo}@{src.branch}?structure=flat"))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return []
        raise OnlineError("online_net", f"jsDelivr: {exc}") from exc
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise OnlineError("online_net", f"jsDelivr: {exc}") from exc
    prefix = f"/{src.folder}/"
    return [_cover(src, e["name"][len(prefix):], int(e.get("size") or 0))
            for e in data.get("files", []) if e.get("name", "").startswith(prefix)]


def fetch_catalog(cache_dir: Path) -> tuple[list[OnlineCover], str]:
    """Todas as capas online. Retorna (capas, origem: "github", "jsdelivr" ou "cache")."""
    cache_file = cache_dir / "online-covers-v2.json"  # v1 era a lista antiga (libretro)
    covers: list[OnlineCover] | None = None
    source = ""
    error: Exception | None = None
    try:
        covers = [c for src in SOURCES for c in _from_github(src)]
        source = "github"
    except Exception as exc:  # noqa: BLE001
        error = exc
        try:
            covers = [c for src in SOURCES for c in _from_jsdelivr(src)]
            source = "jsdelivr"
        except Exception:  # noqa: BLE001
            covers = None
    if covers:
        try:
            cache_dir.mkdir(parents=True, exist_ok=True)
            cache_file.write_text(json.dumps([[c.name, c.size, c.source, c.base, c.page, c.folder] for c in covers], ensure_ascii=False), encoding="utf-8")
        except OSError:
            pass
    else:
        try:
            covers = [OnlineCover(*row) for row in json.loads(cache_file.read_text(encoding="utf-8"))]
            source = "cache"
        except (OSError, ValueError, TypeError):
            raise error if error else OnlineError("online_net")
    covers = [c for c in covers if Path(c.name).suffix.lower() in COVER_EXTS]
    covers.sort(key=lambda c: (c.title.casefold(), c.source != "project"))
    return covers, source


# ---------------------------------------------------------------------------
# Download


def safe_file_name(name: str) -> str:
    name = Path(name.replace("\\", "/")).name
    name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", name).strip(" .")
    return name or "cover.png"


def check_cover_file(path: Path) -> None:
    """Confere se o arquivo e uma imagem ou um .cov valido."""
    if path.suffix.lower() == ".cov":
        if not ms_cov.is_cov(path.read_bytes()):
            raise ValueError("not a COV1 file")
        return
    with Image.open(path) as im:
        im.verify()


def download(cover: OnlineCover, cache_dir: Path, progress: Callable[[int, int], None] | None = None,
             stop: Callable[[], bool] | None = None) -> Path:
    """Baixa a capa para o cache local (uma vez) e retorna o caminho."""
    folder = cache_dir / "online" / cover.source
    if cover.folder:
        folder = folder / safe_file_name(cover.folder)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / safe_file_name(cover.name)
    if target.is_file() and (not cover.size or target.stat().st_size == cover.size):
        return target
    part = target.with_name(target.name + ".part")
    url = cover.url
    for _hop in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp, open(part, "wb") as fh:
                total = int(resp.headers.get("Content-Length") or cover.size or 0)
                done = 0
                while True:
                    if stop and stop():
                        raise InterruptedError()
                    chunk = resp.read(65536)
                    if not chunk:
                        break
                    fh.write(chunk)
                    done += len(chunk)
                    if progress:
                        progress(done, total)
        except urllib.error.HTTPError as exc:
            part.unlink(missing_ok=True)
            if exc.code in (403, 429):
                raise OnlineError("online_rate") from exc
            raise OnlineError("online_net", f"{cover.name}: {exc}") from exc
        except (urllib.error.URLError, OSError) as exc:
            part.unlink(missing_ok=True)
            raise OnlineError("online_net", f"{cover.name}: {exc}") from exc
        except InterruptedError:
            part.unlink(missing_ok=True)
            raise
        head = part.read_bytes()[:300]
        # Link simbolico no repositorio: o "arquivo" e o nome do arquivo de verdade.
        if len(head) < 300 and Path(head.decode("utf-8", "ignore").strip()).suffix.lower() in COVER_EXTS and b"\0" not in head:
            url = cover.base + urllib.parse.quote(Path(head.decode("utf-8").strip()).name)
            continue
        try:
            if Path(cover.name).suffix.lower() == ".cov":
                if not ms_cov.is_cov(part.read_bytes()):
                    raise ValueError("COV1")
            else:
                with Image.open(part) as im:
                    im.verify()
        except Exception as exc:  # noqa: BLE001
            part.unlink(missing_ok=True)
            raise OnlineError("online_bad_image", cover.name) from exc
        part.replace(target)
        return target
    part.unlink(missing_ok=True)
    raise OnlineError("online_bad_image", cover.name)


def move_to_covers(cached: Path, cover_dir: Path, copy: bool = False, name: str | None = None) -> Path:
    """Move (ou copia) a capa para a pasta de capas; nao sobrescreve uma capa diferente."""
    cover_dir.mkdir(parents=True, exist_ok=True)
    dest = cover_dir / safe_file_name(name or cached.name)
    if dest.exists():
        if dest.resolve() == cached.resolve():
            return dest
        if dest.stat().st_size == cached.stat().st_size and dest.read_bytes() == cached.read_bytes():
            if not copy:
                cached.unlink(missing_ok=True)
            return dest
        stem, suffix, n = dest.stem, dest.suffix, 2
        while dest.exists():
            dest = cover_dir / f"{stem} ({n}){suffix}"
            n += 1
    if copy:
        shutil.copy2(cached, dest)
    else:
        shutil.move(str(cached), str(dest))
    return dest


def scan_local(folder: Path, stop: Callable[[], bool] | None = None, progress: Callable[[int], None] | None = None) -> dict[str, Path]:
    """Capas (PNG/JPG ou .cov) de uma pasta do computador, com subpastas. Retorna nome -> caminho."""
    found: dict[str, Path] = {}
    for path in folder.rglob("*"):
        if stop and stop():
            raise InterruptedError()
        try:
            if path.suffix.lower() in COVER_EXTS and path.is_file():
                found.setdefault(path.name, path)
                if progress and len(found) % 50 == 0:
                    progress(len(found))
        except OSError:
            continue
    return found


__all__ = ["COVER_EXTS", "IMAGE_EXTS", "OnlineCover", "OnlineError", "PAGE_URL", "PROJECT_PAGE", "SOURCES", "USER_AGENT",
           "best_match", "check_cover_file", "download", "fetch_catalog", "matches_search", "move_to_covers",
           "normalize_key", "safe_file_name", "scan_local", "tags", "title_key"]
