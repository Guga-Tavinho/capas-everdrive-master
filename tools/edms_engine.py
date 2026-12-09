"""Motor da EDMS Cover Tools: le o cartao SD do EverDrive Master System,
associa uma capa a cada jogo, converte e grava os arquivos .cov.

Regras da firmware de capas (Source/fat.c e Source/sys_sms.c):
  - a capa de "Jogo.sms" e o arquivo "Jogo.cov" na mesma pasta (o nome e
    comparado sem diferenciar maiusculas);
  - cada pasta mostra no maximo 128 capas; as outras sao ignoradas;
  - a firmware le no maximo 512 itens por pasta (jogos, pastas e capas juntos);
  - arquivos ocultos e nomes que comecam com "." sao ignorados;
  - nomes curtos do DOS (8.3, como "SONIC.SMS"), sem nome longo, nunca casam
    com a capa: a firmware ve "SONIC   SMS", sem o ponto.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import shutil
import stat
import threading
import unicodedata
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Callable

from PIL import Image

import edms_online as online
import ms_cov

ENGINE_VERSION = "cov1-v1"
ROM_EXTS = {".sms", ".sg", ".sc", ".gg"}
MAX_COVERS_DIR = 128
MAX_ENTRIES_DIR = 512
RECOMMENDED_GAMES = 54
MAX_NAME = 208
NO_COVER = "-"
MAP_FILE_NAME = "cover-map.csv"
CROP_FILE_NAME = "cover-crops.json"
SKIP_DIRS = {"system volume information", "$recycle.bin"}

Crop = ms_cov.Crop


def app_data_dir() -> Path:
    override = os.environ.get("EDMS_COVER_TOOLS_HOME")
    if override:
        path = Path(override)
    else:
        base = os.environ.get("LOCALAPPDATA") or os.environ.get("APPDATA") or str(Path.home())
        path = Path(base) / "EDMS-Cover-Tools"
    path.mkdir(parents=True, exist_ok=True)
    return path


# ---------------------------------------------------------------------------
# Nomes


_SHORT_OK = re.compile(r"^[A-Za-z0-9!#$%&'()\-@^_`{}~]+$")


def is_short_name(name: str) -> bool:
    """O Windows grava este nome sem nome longo (so 8.3)? Ai a firmware nao acha a capa."""
    if name.count(".") > 1 or name.startswith("."):
        return False
    base, _, ext = name.partition(".")
    if not (1 <= len(base) <= 8 and len(ext) <= 3):
        return False
    if not _SHORT_OK.match(base) or (ext and not _SHORT_OK.match(ext)):
        return False
    if not all(ord(c) < 128 for c in name):
        return False

    def one_case(part: str) -> bool:
        letters = [c for c in part if c.isalpha()]
        return not letters or all(c.isupper() for c in letters) or all(c.islower() for c in letters)

    return one_case(base) and one_case(ext)


def cover_name_for(rom_name: str) -> str:
    """Mesmo calculo da firmware: troca a ultima extensao por .cov.

    Se "Nome.cov" ficasse so com nome curto 8.3 (ex.: ROM "ZILLION.Sms"), a
    firmware nao acharia a capa: ".Cov" obriga o Windows a gravar o nome longo,
    e a firmware compara sem diferenciar maiusculas."""
    stem = rom_name.rsplit(".", 1)[0] if "." in rom_name else rom_name
    return stem + (".Cov" if is_short_name(stem + ".cov") else ".cov")


def fixed_rom_name(rom_name: str) -> str | None:
    """Novo nome para uma ROM com nome curto 8.3, para a firmware achar a capa.

    "SONIC.SMS" -> "Sonic.sms", "E-SWAT.sms" -> "E-Swat.sms", "1942.SMS" -> "1942.Sms"."""
    if not is_short_name(rom_name):
        return None
    base, dot, ext = rom_name.partition(".")
    new_base = base.title() if base.upper() == base else base.title()
    new_ext = ext.lower()
    candidate = f"{new_base}{dot}{new_ext}"
    if is_short_name(candidate):
        candidate = f"{base}{dot}{ext[:1].upper()}{ext[1:].lower()}" if len(ext) > 1 else None
    if candidate is None or is_short_name(candidate):
        return None
    return candidate


def _hidden(entry: os.DirEntry) -> bool:
    if entry.name.startswith("."):
        return True
    try:
        attrs = entry.stat(follow_symlinks=False).st_file_attributes  # type: ignore[attr-defined]
    except (AttributeError, OSError):
        return False
    return bool(attrs & stat.FILE_ATTRIBUTE_HIDDEN)


# ---------------------------------------------------------------------------
# Modelo


@dataclass
class Folder:
    path: Path
    rel: str  # "" = raiz
    games: int = 0
    entries: int = 0  # itens que a firmware conta (pastas, jogos, capas, outros)
    covers: dict[str, Path] = field(default_factory=dict)  # nome em minusculas -> arquivo .cov
    ordered: bool = True  # itens em ordem alfabetica no cartao (como o EverDrive vai listar)

    @property
    def label(self) -> str:
        return self.rel or "/"


@dataclass
class Game:
    rom: Path
    rel: str
    stem: str
    folder: Folder
    cov_name: str
    sd_cov: Path | None = None
    cover: Path | None = None
    source: str = ""  # "auto", "manual", "none" (sem capa por escolha) ou ""
    short_name: bool = False

    @property
    def has_cover(self) -> bool:
        return self.cover is not None

    @property
    def on_sd(self) -> bool:
        return self.sd_cov is not None

    @property
    def keeps_sd(self) -> bool:
        """Sem capa escolhida aqui: fica a capa que ja esta no cartao."""
        return self.cover is None and self.on_sd and self.source != "none"

    @property
    def will_have_cover(self) -> bool:
        return self.cover is not None or self.keeps_sd

    @property
    def target(self) -> Path:
        return self.sd_cov or (self.rom.parent / self.cov_name)


@dataclass
class Library:
    root: Path | None = None
    cover_dir: Path | None = None
    games: list[Game] = field(default_factory=list)
    folders: dict[str, Folder] = field(default_factory=dict)
    images: list[Path] = field(default_factory=list)
    used_images: set[Path] = field(default_factory=set)
    crops: dict[str, Crop] = field(default_factory=dict)
    manual: dict[str, str] = field(default_factory=dict)  # rel do jogo (maiusculas) -> capa ou NO_COVER
    map_errors: list[str] = field(default_factory=list)

    def orphans(self) -> list[Path]:
        """Capas no cartao sem nenhum jogo com o mesmo nome na pasta."""
        used = {g.sd_cov for g in self.games if g.sd_cov is not None}
        return [p for f in self.folders.values() for p in f.covers.values() if p not in used]

    def folder_after(self, folder: Folder) -> tuple[int, int]:
        """(capas, itens) da pasta depois de gravar o que esta escolhido aqui."""
        add = sum(1 for g in self.games if g.folder is folder and g.cover is not None and not g.on_sd)
        rem = sum(1 for g in self.games if g.folder is folder and g.on_sd and g.source == "none")
        return len(folder.covers) + add - rem, folder.entries + add - rem


# ---------------------------------------------------------------------------
# Varredura


def scan_images(cover_dir: Path | None) -> list[Path]:
    if cover_dir is None or not cover_dir.is_dir():
        return []
    return sorted((p for p in cover_dir.iterdir() if p.is_file() and p.suffix.lower() in online.COVER_EXTS), key=lambda p: p.name.upper())


def scan_card(root: Path | None, stop: Callable[[], bool] | None = None) -> tuple[list[Game], dict[str, Folder]]:
    games: list[Game] = []
    folders: dict[str, Folder] = {}
    if root is None or not root.is_dir():
        return games, folders

    def walk(path: Path, rel: str) -> None:
        if stop and stop():
            raise InterruptedError()
        folder = Folder(path, rel)
        folders[rel] = folder
        subdirs: list[tuple[Path, str]] = []
        roms: list[Path] = []
        try:
            entries = list(os.scandir(path))
        except OSError:
            return
        for e in entries:  # ordem do diretorio, a mesma que o EverDrive mostra
            if _hidden(e):
                continue
            folder.entries += 1
            try:
                is_dir = e.is_dir(follow_symlinks=False)
            except OSError:
                continue
            if is_dir:
                if e.name.lower() not in SKIP_DIRS and not e.name.lower().endswith(".edms-sort"):
                    subdirs.append((Path(e.path), f"{rel}/{e.name}" if rel else e.name))
                continue
            ext = os.path.splitext(e.name)[1].lower()
            if ext == ".cov":
                folder.covers[e.name.lower()] = Path(e.path)
            elif ext in ROM_EXTS:
                roms.append(Path(e.path))
        for rom in roms:
            cov = cover_name_for(rom.name)
            games.append(Game(rom=rom, rel=f"{rel}/{rom.name}" if rel else rom.name, stem=rom.stem, folder=folder, cov_name=cov,
                              sd_cov=folder.covers.get(cov.lower()), short_name=is_short_name(rom.name)))
        folder.games = len(roms)
        folder.ordered = in_order(path)
        for sub, sub_rel in subdirs:
            walk(sub, sub_rel)

    walk(root, "")
    games.sort(key=lambda g: (g.folder.rel.casefold(), g.stem.casefold()))
    return games, folders


def folder_entries(folder: Path) -> list[tuple[str, bool]]:
    """Itens de uma pasta como o EverDrive lista: ordem do diretorio, sem capas nem ocultos."""
    out = []
    try:
        for e in os.scandir(folder):
            if _hidden(e) or e.name.lower().endswith((".cov", ".edms-sort")) or e.name.lower() in SKIP_DIRS:
                continue
            try:
                out.append((e.name, e.is_dir(follow_symlinks=False)))
            except OSError:
                continue
    except OSError:
        pass
    return out


def looks_like_everdrive(root: str | Path) -> bool:
    """Cartao do EverDrive Master System? (nao confunde com o cartao do Mega Drive)."""
    p = Path(root)
    try:
        if (p / "EDMD").is_dir():
            return False
        if any(e.name.lower() == "msos.mso" for e in os.scandir(p) if e.is_file()):
            return True
        for base in [p] + [Path(e.path) for e in os.scandir(p) if e.is_dir() and not _hidden(e)][:40]:
            for e in os.scandir(base):
                if e.is_file() and os.path.splitext(e.name)[1].lower() in (".sms", ".cov"):
                    return True
    except OSError:
        return False
    return False


# ---------------------------------------------------------------------------
# Escolhas manuais (CSV: colunas cover,rom) e recortes


def read_manual_map(path: Path | None) -> dict[str, str]:
    result: dict[str, str] = {}
    if path is None or not path.is_file():
        return result
    text = path.read_text(encoding="utf-8-sig")
    for row in csv.DictReader(text.splitlines()):
        lower = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k}
        cover, rom = lower.get("cover", ""), lower.get("rom", "")
        if rom and cover:
            result[rom.replace("\\", "/")] = cover
    return result


def write_manual_map(path: Path, manual: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["cover", "rom"])
        for rom, cover in sorted(manual.items(), key=lambda kv: kv[0].upper()):
            w.writerow([cover, rom])


def read_crops(path: Path | None) -> dict[str, Crop]:
    if path is None or not path.is_file():
        return {}
    try:
        raw = json.loads(path.read_text(encoding="utf-8-sig"))
        crops = raw.get("crops", {}) if isinstance(raw, dict) else {}
        return {k.upper(): tuple(float(x) for x in v) for k, v in crops.items() if isinstance(v, list) and len(v) == 4}  # type: ignore[misc]
    except (OSError, ValueError, TypeError):
        return {}


def save_crop(path: Path, image: Path, crop: Crop | None) -> None:
    raw: dict = {}
    if path.is_file():
        try:
            raw = json.loads(path.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError):
            raw = {}
    crops = raw.get("crops") if isinstance(raw.get("crops"), dict) else {}
    for key in [k for k in crops if k.upper() == image.name.upper()]:
        crops.pop(key, None)
    if crop is not None:
        crops[image.name] = [round(float(v), 6) for v in crop]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"version": 1, "target": "112x144", "crops": crops}, indent=2, ensure_ascii=False), encoding="utf-8")


def crop_for(lib: Library, image: Path) -> Crop | None:
    if image.suffix.lower() == ".cov":
        return None
    return lib.crops.get(image.name.upper())


# ---------------------------------------------------------------------------
# Associacao


def build_library(root: Path | None, cover_dir: Path | None, map_path: Path | None, crop_path: Path | None,
                  variants: bool = True) -> Library:
    lib = Library(root=root, cover_dir=cover_dir)
    lib.games, lib.folders = scan_card(root)
    lib.images = scan_images(cover_dir)
    lib.crops = read_crops(crop_path)
    try:
        lib.manual = {k.upper(): v for k, v in read_manual_map(map_path).items()}
    except (OSError, UnicodeDecodeError, csv.Error) as exc:
        lib.map_errors.append(str(exc))
    rematch(lib, variants)
    return lib


def _local_list(images: list[Path]) -> tuple[list[online.OnlineCover], dict[str, Path]]:
    covers = [online.OnlineCover(p.name, 0, "local") for p in images]
    return covers, {p.name: p for p in images}


def rematch(lib: Library, variants: bool = True) -> None:
    covers, by_name = _local_list(lib.images)
    by_lower = {p.name.lower(): p for p in lib.images}
    for g in lib.games:
        g.cover, g.source = None, ""
        value = lib.manual.get(g.rel.upper())
        if value == NO_COVER:
            g.source = "none"
            continue
        if value is not None:
            path = by_lower.get(Path(value).name.lower()) if "/" not in value and "\\" not in value else None
            if path is None and Path(value).is_file():
                path = Path(value)
            if path is None:
                lib.map_errors.append(f"{g.rel}: {value}")
            else:
                g.cover, g.source = path, "manual"
                continue
        # Uma capa que ja esta no cartao so e trocada automaticamente por outra de nome igual,
        # nunca por uma associada so pelo titulo (outra regiao ou versao).
        best = online.best_match(g.stem, covers, variants and not g.on_sd)
        if best is not None:
            g.cover, g.source = by_name[best.name], "auto"
    lib.used_images = {g.cover for g in lib.games if g.cover is not None}


def set_manual(lib: Library, game: Game, cover: Path | None, map_path: Path) -> None:
    """cover=None marca o jogo como 'sem capa'."""
    if cover is None:
        value = NO_COVER
    elif lib.cover_dir is not None and cover.parent.resolve() == lib.cover_dir.resolve():
        value = cover.name
    else:
        value = str(cover)
    lib.manual[game.rel.upper()] = value
    _save_manual(lib, map_path)


def clear_manual(lib: Library, game: Game, map_path: Path) -> None:
    lib.manual.pop(game.rel.upper(), None)
    _save_manual(lib, map_path)


def _save_manual(lib: Library, map_path: Path) -> None:
    by_upper = {g.rel.upper(): g.rel for g in lib.games}
    write_manual_map(map_path, {by_upper.get(k, k): v for k, v in lib.manual.items()})


def suggest_covers(lib: Library, game: Game, limit: int = 60) -> list[Path]:
    """Capas parecidas com o nome do jogo, melhores primeiro."""
    target = online.title_key(game.stem)
    words = [w for w in _words(game.stem) if len(w) > 1]
    scored = []
    for image in lib.images:
        tk = online.title_key(image.stem)
        if tk == target:
            score = 1000
        elif target and (tk.startswith(target) or target.startswith(tk)):
            score = 500
        else:
            iw = set(_words(image.stem))
            score = sum(10 for w in words if w in iw)
        if score > 0:
            scored.append((-score, image.name.upper(), image))
    scored.sort()
    return [s[2] for s in scored[:limit]]


def _words(text: str) -> list[str]:
    text = re.sub(r"[\(\[][^\)\]]*[\)\]]", " ", text)
    return [w for w in re.split(r"[^a-z0-9]+", text.lower()) if w]


# ---------------------------------------------------------------------------
# Conversao com cache


class ConvertCache:
    def __init__(self, root: Path | None = None) -> None:
        self.root = root or (app_data_dir() / "cache")
        self.root.mkdir(parents=True, exist_ok=True)
        self._locks: dict[str, threading.Lock] = {}
        self._guard = threading.Lock()

    def _lock(self, key: str) -> threading.Lock:
        with self._guard:
            return self._locks.setdefault(key, threading.Lock())

    def cov(self, image: Path, crop: Crop | None) -> bytes:
        """Bytes do .cov desta capa (um .cov e usado como esta)."""
        if image.suffix.lower() == ".cov":
            data = image.read_bytes()
            if not ms_cov.is_cov(data):
                raise ValueError(f"{image.name}: .cov invalido")
            return data
        st = image.stat()
        key = hashlib.sha1(f"{ENGINE_VERSION}|{image.resolve()}|{st.st_size}|{st.st_mtime_ns}|{crop}".encode("utf-8")).hexdigest()
        path = self.root / (key + ".cov")
        with self._lock(key):
            if path.is_file():
                data = path.read_bytes()
                if ms_cov.is_cov(data):
                    return data
            data = ms_cov.encode_file(image, crop)
            tmp = path.with_name(f"{key}.{os.getpid()}.{threading.get_ident()}.part")
            try:
                tmp.write_bytes(data)
                os.replace(tmp, path)
            except OSError:
                tmp.unlink(missing_ok=True)
            return data

    def preview(self, image: Path, crop: Crop | None) -> Image.Image:
        return ms_cov.decode(self.cov(image, crop))

    def clear(self) -> int:
        n = 0
        for p in self.root.glob("*.cov"):
            p.unlink(missing_ok=True)
            n += 1
        return n


def read_sd_cover(game: Game) -> Image.Image | None:
    if game.sd_cov is None:
        return None
    try:
        return ms_cov.decode_file(game.sd_cov)
    except Exception:
        return None


# ---------------------------------------------------------------------------
# Gravacao


@dataclass
class Change:
    game: Game
    action: str  # "add", "replace", "remove"
    data: bytes | None = None


@dataclass
class FolderWarning:
    folder: Folder
    covers: int
    entries: int


Progress = Callable[[int, int], None]
Log = Callable[[str], None]


def prepare_write(lib: Library, games: list[Game], cache: ConvertCache, progress: Progress | None = None,
                  stop: Callable[[], bool] | None = None) -> tuple[list[Change], list[dict[str, str]], list[FolderWarning]]:
    """O que muda no cartao para estes jogos ficarem com a capa escolhida. Nao grava nada."""
    progress = progress or (lambda *_a: None)
    changes: list[Change] = []
    failures: list[dict[str, str]] = []
    progress(0, len(games))
    for i, g in enumerate(games, start=1):
        if stop and stop():
            raise InterruptedError()
        if g.cover is not None:
            try:
                data = cache.cov(g.cover, crop_for(lib, g.cover))
            except Exception as exc:  # noqa: BLE001 - o resto continua
                failures.append({"image": g.cover.name, "rom": g.rel, "error": str(exc)})
                progress(i, len(games))
                continue
            if g.sd_cov is None:
                changes.append(Change(g, "add", data))
            else:
                try:
                    same = g.sd_cov.read_bytes() == data
                except OSError:
                    same = False
                if not same:
                    changes.append(Change(g, "replace", data))
        elif g.source == "none" and g.sd_cov is not None:
            changes.append(Change(g, "remove"))
        progress(i, len(games))

    warnings = []
    touched = {id(c.game.folder): c.game.folder for c in changes}
    for folder in touched.values():
        add = sum(1 for c in changes if c.game.folder is folder and c.action == "add")
        rem = sum(1 for c in changes if c.game.folder is folder and c.action == "remove")
        covers, entries = len(folder.covers) + add - rem, folder.entries + add - rem
        if covers > MAX_COVERS_DIR or entries > MAX_ENTRIES_DIR:
            warnings.append(FolderWarning(folder, covers, entries))
    return changes, failures, warnings


def _backup(path: Path, root: Path | None, backup_dir: Path) -> None:
    try:
        rel = path.relative_to(root) if root else Path(path.name)
    except ValueError:
        rel = Path(path.name)
    dest = backup_dir / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, dest)


def _write_file(dest: Path, data: bytes) -> None:
    tmp = dest.with_name(dest.name + ".tmp")
    try:
        with open(tmp, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, dest)
    finally:
        tmp.unlink(missing_ok=True)
    if dest.read_bytes() != data:
        raise OSError(f"{dest}: verificacao falhou")


def apply_write(lib: Library, changes: list[Change], report_root: Path, backup: bool = True,
                progress: Progress | None = None, log: Log | None = None) -> dict:
    progress = progress or (lambda *_a: None)
    log = log or (lambda _t: None)
    run_dir = report_root / datetime.now().strftime("run-%Y%m%d-%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    backup_dir = run_dir / "backup-cov" if backup else None
    done: list[dict[str, str]] = []
    failures: list[dict[str, str]] = []
    progress(0, len(changes))
    for i, ch in enumerate(changes, start=1):
        g = ch.game
        try:
            if ch.action in ("replace", "remove") and backup_dir is not None and g.sd_cov is not None and g.sd_cov.is_file():
                _backup(g.sd_cov, lib.root, backup_dir)
            if ch.action == "remove":
                assert g.sd_cov is not None
                g.sd_cov.unlink()
                g.folder.covers.pop(g.sd_cov.name.lower(), None)
                g.folder.entries -= 1
                g.sd_cov = None
            else:
                dest = g.target
                _write_file(dest, ch.data or b"")
                if g.sd_cov is None:
                    g.folder.covers[dest.name.lower()] = dest
                    g.folder.entries += 1
                    g.sd_cov = dest
            done.append({"rom": g.rel, "action": ch.action, "cover": g.cover.name if g.cover else ""})
            log(f"{'+' if ch.action == 'add' else '~' if ch.action == 'replace' else '-'} {g.rel}")
        except Exception as exc:  # noqa: BLE001
            failures.append({"rom": g.rel, "action": ch.action, "error": str(exc)})
            log(f"ERRO {g.rel}: {exc}")
        progress(i, len(changes))
    report = {
        "tool": "EDMS Cover Tools",
        "engine": ENGINE_VERSION,
        "root": str(lib.root),
        "added": sum(1 for d in done if d["action"] == "add"),
        "replaced": sum(1 for d in done if d["action"] == "replace"),
        "removed": sum(1 for d in done if d["action"] == "remove"),
        "backup_dir": str(backup_dir) if backup_dir and backup_dir.exists() else None,
        "done": done,
        "failures": failures,
    }
    (run_dir / "write-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    report["run_dir"] = str(run_dir)
    return report


def delete_covers(lib: Library, paths: list[Path], report_root: Path, backup: bool = True, tag: str = "delete") -> dict:
    """Apaga estes .cov do cartao (com copia na pasta de relatorio, se `backup`)."""
    backup_dir = report_root / datetime.now().strftime(f"{tag}-%Y%m%d-%H%M%S") / "backup-cov" if backup and paths else None
    deleted, errors = [], []
    for p in paths:
        try:
            if backup_dir is not None:
                _backup(p, lib.root, backup_dir)
            p.unlink()
            deleted.append(p)
        except OSError as exc:
            errors.append(f"{p}: {exc}")
    return {"deleted": deleted, "errors": errors, "backup_dir": str(backup_dir) if backup_dir else None}


def fix_short_name(game: Game) -> Path:
    """Renomeia a ROM (e a capa que ja estiver no cartao) para um nome que a firmware casa."""
    new = fixed_rom_name(game.rom.name)
    if new is None:
        raise ValueError(game.rom.name)
    dest = game.rom.with_name(new)
    if dest.exists() and dest.name.lower() != game.rom.name.lower():
        raise FileExistsError(str(dest))
    # So muda maiusculas/minusculas: o Windows precisa de um nome intermediario.
    tmp = game.rom.with_name(game.rom.name + ".edms-rename")
    os.replace(game.rom, tmp)
    os.replace(tmp, dest)
    if game.sd_cov is not None:
        cov_dest = game.sd_cov.with_name(cover_name_for(new))
        tmp = game.sd_cov.with_name(game.sd_cov.name + ".edms-rename")
        os.replace(game.sd_cov, tmp)
        os.replace(tmp, cov_dest)
    return dest


def all_sd_covers(lib: Library) -> list[Path]:
    return [p for f in lib.folders.values() for p in f.covers.values()]


# ---------------------------------------------------------------------------
# Organizar jogos em subpastas por letra


ORGANIZE_MODES = ("letter", "pair")
DIGITS_GROUP = "0-9"


def first_letter(name: str) -> str:
    """Primeira letra ou numero do nome, sem acento ("Éxito" -> "E"); "" se nao tiver."""
    for ch in name:
        base = unicodedata.normalize("NFKD", ch)[:1].upper()
        if base.isascii() and base.isalnum():
            return base
    return ""


def organize_group(name: str, mode: str) -> str:
    """Subpasta do jogo: "A", "B"... (mode "letter") ou "A-B", "C-D"... (mode "pair").
    Numeros e simbolos vao para "0-9"."""
    c = first_letter(name)
    if not c.isalpha():
        return DIGITS_GROUP
    if mode == "pair":
        i = (ord(c) - ord("A")) // 2 * 2
        a, b = chr(ord("A") + i), chr(min(ord("Z"), ord("A") + i + 1))
        return f"{a}-{b}"
    return c


@dataclass
class Move:
    game: Game
    group: str
    error: str = ""  # motivo para nao mover (nome repetido na pasta de destino)


def plan_organize(lib: Library, folder: Folder, mode: str) -> list[Move]:
    """Para onde vai cada jogo que esta direto nesta pasta. Nao mexe em nada."""
    games = sorted((g for g in lib.games if g.folder is folder), key=lambda g: g.rom.name.casefold())
    moves = []
    for g in games:
        group = organize_group(g.stem, mode)
        dest_dir = folder.path / group
        error = ""
        if (dest_dir / g.rom.name).exists():
            error = "rom"
        elif g.sd_cov is not None and (dest_dir / g.sd_cov.name).exists():
            error = "cov"
        moves.append(Move(g, group, error))
    return moves


def apply_organize(lib: Library, folder: Folder, moves: list[Move], report_root: Path, map_path: Path | None,
                   progress: Progress | None = None, log: Log | None = None) -> dict:
    """Cria as subpastas e move cada ROM (e a capa dela) para la.

    As pastas sao criadas em ordem alfabetica e os jogos movidos em ordem de nome,
    porque o EverDrive lista os itens na ordem em que foram gravados na pasta."""
    progress = progress or (lambda *_a: None)
    log = log or (lambda _t: None)
    todo = [m for m in moves if not m.error]
    done: list[dict[str, str]] = []
    failures: list[dict[str, str]] = [{"rom": m.game.rel, "error": m.error} for m in moves if m.error]
    progress(0, len(todo))
    for group in sorted({m.group for m in todo}):
        (folder.path / group).mkdir(exist_ok=True)
    for i, m in enumerate(sorted(todo, key=lambda m: (m.group, m.game.rom.name.casefold())), start=1):
        g = m.game
        dest_dir = folder.path / m.group
        try:
            os.rename(g.rom, dest_dir / g.rom.name)  # rename nao sobrescreve: falha se ja existir
            if g.sd_cov is not None:
                try:
                    os.rename(g.sd_cov, dest_dir / g.sd_cov.name)
                except OSError:
                    os.rename(dest_dir / g.rom.name, g.rom)  # desfaz: o jogo fica onde estava, com a capa
                    raise
            new_rel = f"{folder.rel}/{m.group}/{g.rom.name}" if folder.rel else f"{m.group}/{g.rom.name}"
            if g.rel.upper() in lib.manual:  # a capa escolhida a mao acompanha o jogo
                lib.manual[new_rel.upper()] = lib.manual.pop(g.rel.upper())
            done.append({"from": g.rel, "to": new_rel, "cover": g.sd_cov.name if g.sd_cov else ""})
            log(f"{g.rel}  →  {m.group}/")
            g.rom, g.rel = dest_dir / g.rom.name, new_rel
            if g.sd_cov is not None:
                g.sd_cov = dest_dir / g.sd_cov.name
        except OSError as exc:
            failures.append({"rom": g.rel, "error": str(exc)})
            log(f"ERRO {g.rel}: {exc}")
        progress(i, len(todo))
    if map_path is not None and done:
        _save_manual(lib, map_path)
    run_dir = report_root / datetime.now().strftime("organize-%Y%m%d-%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)
    report = {"tool": "EDMS Cover Tools", "root": str(lib.root), "folder": folder.rel, "moved": done, "failures": failures}
    (run_dir / "organize-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    report["run_dir"] = str(run_dir)
    return report


# ---------------------------------------------------------------------------
# Ordem alfabetica no cartao (o que o FatSorter faz)
#
# O EverDrive lista os itens na ordem em que estao gravados na pasta (FAT).
# Sem mexer direto no disco, so movendo (renomeando) dentro do mesmo cartao:
#   - subpasta: cria uma pasta nova ao lado ("Nome.edms-sort"), move os itens
#     para ela ja em ordem, apaga a pasta antiga (vazia) e da o nome antigo a
#     nova. Pasta nova nao tem buracos de arquivos apagados, entao o Windows grava
#     cada item logo depois do anterior. A pasta de cima muda de ordem: por isso
#     as pastas sao ordenadas da mais funda para a raiz.
#   - raiz (nao pode ser trocada): tira tudo para uma pasta temporaria e devolve em
#     ordem. Funciona quando a raiz ainda tem espaco livre no fim, o normal; depois
#     a ordem e conferida.

SORT_SUFFIX = ".edms-sort"
SORT_ORIGIN = "origin.txt"
SORT_ITEMS = "items"


def filesystem(path: Path) -> str:
    """Sistema de arquivos do volume ("FAT32", "exFAT", "NTFS"...), ou "" se nao souber."""
    try:
        import ctypes
        name = ctypes.create_unicode_buffer(64)
        anchor = Path(path).anchor or str(path)
        if not ctypes.windll.kernel32.GetVolumeInformationW(ctypes.c_wchar_p(anchor), None, 0, None, None, None, name, 64):
            return ""
        return name.value
    except Exception:  # noqa: BLE001
        return ""


def can_sort(path: Path | None) -> bool:
    return path is not None and filesystem(path).upper() in ("FAT", "FAT12", "FAT16", "FAT32")


def sort_key(name: str, is_dir: bool, hidden: bool = False) -> tuple:
    """Pastas primeiro, depois arquivos pelo nome sem extensao ("Jogo" antes de "Jogo 2"),
    com a capa logo depois da ROM; ocultos no fim."""
    if is_dir:
        return (2 if hidden else 0, name.casefold(), 0, name)
    stem, ext = os.path.splitext(name)
    return (2 if hidden else 1, stem.casefold(), 1 if ext.lower() == ".cov" else 0, name.casefold())


def in_order(folder: Path) -> bool:
    items = folder_entries(folder)
    return items == sorted(items, key=lambda it: sort_key(it[0], it[1]))


def _sort_candidates(lib: Library) -> list[Path]:
    """Pastas que o EverDrive mostra com jogos (as que tem ROMs e as de cima), da mais funda para a raiz."""
    if lib.root is None:
        return []
    wanted: set[str] = set()
    for f in lib.folders.values():
        if f.games:
            parts = f.rel.split("/") if f.rel else []
            for i in range(len(parts) + 1):
                wanted.add("/".join(parts[:i]))
    out = [lib.folders[rel].path for rel in wanted if rel in lib.folders]
    out.sort(key=lambda p: (-len(p.parts), str(p).casefold()))
    return out


def folders_to_sort(lib: Library) -> list[Path]:
    return [p for p in _sort_candidates(lib) if not in_order(p)]


def _entries(folder: Path) -> list[tuple[str, bool, bool]]:
    out = []
    for e in os.scandir(folder):
        if e.name.lower() in SKIP_DIRS:
            continue
        out.append((e.name, e.is_dir(follow_symlinks=False), _hidden(e)))
    return sorted(out, key=lambda it: sort_key(*it))


def _move_all(src: Path, dest: Path, log: Log) -> list[str]:
    """Move os itens de `src` para `dest`, em ordem. Nao sobrescreve nada."""
    errors = []
    for name, _d, _h in _entries(src):
        try:
            os.rename(src / name, dest / name)
        except OSError as exc:
            errors.append(f"{src / name}: {exc}")
            log(f"ERRO {src / name}: {exc}")
    return errors


def _root_tmp(vol: Path) -> tuple[Path, Path]:
    return vol / ("EDMS-SORT" + SORT_SUFFIX), vol / ("EDMS-SORT1" + SORT_SUFFIX)


def pending_sort(root: Path | None) -> list[Path]:
    """Pastas de uma ordenacao que nao terminou (cartao tirado no meio)."""
    if root is None or not root.is_dir():
        return []
    found = [p for p in _root_tmp(Path(root.anchor)) if p.is_dir()]
    for dirpath, dirnames, _files in os.walk(root):
        for d in list(dirnames):
            if d.lower().endswith(SORT_SUFFIX):
                p = Path(dirpath) / d
                if p not in found:
                    found.append(p)
                dirnames.remove(d)
            elif d.lower() in SKIP_DIRS:
                dirnames.remove(d)
    return found


def recover_sort(root: Path, log: Log | None = None) -> list[str]:
    """Termina uma ordenacao interrompida: tudo volta para a pasta de origem."""
    log = log or (lambda _t: None)
    vol = Path(root.anchor)
    errors: list[str] = []
    tmp, tmp1 = _root_tmp(vol)
    for p in pending_sort(root):
        if p == tmp1:  # parou antes de virar EDMS-SORT.edms-sort\items: tudo era da raiz
            errs = _move_all(p, vol, log)
        elif p == tmp:
            items = p / SORT_ITEMS
            errs = _move_all(items, vol, log) if items.is_dir() else []
            if not errs:
                (p / SORT_ORIGIN).unlink(missing_ok=True)
                if items.is_dir():
                    items.rmdir()
        else:
            target = p.with_name(p.name[: -len(SORT_SUFFIX)])
            if target.exists():
                errs = _move_all(p, target, log)
            else:  # parou entre apagar a pasta antiga e renomear a nova
                os.rename(p, target)
                errs = []
                p = None  # type: ignore[assignment]
        errors += errs
        if not errs and p is not None:
            try:
                p.rmdir()
            except OSError as exc:
                errors.append(f"{p}: {exc}")
    return errors


def sort_folder(folder: Path, log: Log | None = None) -> bool:
    """Deixa os itens desta pasta em ordem alfabetica no cartao. True se ficou em ordem."""
    log = log or (lambda _t: None)
    vol = Path(folder.anchor)
    if folder.resolve() == vol.resolve():
        _sort_root(vol, log)
    else:
        new = folder.with_name(folder.name + SORT_SUFFIX)
        new.mkdir()
        try:
            for name, _d, _h in _entries(folder):
                os.rename(folder / name, new / name)
        except OSError:
            _move_all(new, folder, log)
            new.rmdir()
            raise
        if any(os.scandir(folder)):  # sobrou algo que nao pode ser movido: volta tudo
            _move_all(new, folder, log)
            new.rmdir()
            return in_order(folder)
        folder.rmdir()
        os.rename(new, folder)
    return in_order(folder)


def _sort_root(vol: Path, log: Log) -> None:
    # A pasta temporaria e criada depois de tirar tudo, no primeiro espaco livre,
    # e os itens voltam depois dela.
    tmp, tmp1 = _root_tmp(vol)
    tmp1.mkdir()
    try:
        for name, _d, _h in _entries(vol):
            if vol / name != tmp1:
                os.rename(vol / name, tmp1 / name)
        tmp.mkdir()
        (tmp / SORT_ORIGIN).write_text("", encoding="utf-8")
        os.rename(tmp1, tmp / SORT_ITEMS)
    except OSError:
        errors = recover_sort(vol, log)
        if errors:
            raise RuntimeError("; ".join(errors))
        raise
    errors = _move_all(tmp / SORT_ITEMS, vol, log)
    if errors:
        raise RuntimeError("; ".join(errors))
    (tmp / SORT_ORIGIN).unlink()
    (tmp / SORT_ITEMS).rmdir()
    tmp.rmdir()


def sort_card(lib: Library, progress: Progress | None = None, log: Log | None = None) -> dict:
    """Ordena as pastas fora de ordem. Devolve {"sorted": [...], "still": [...], "errors": [...]}."""
    progress = progress or (lambda *_a: None)
    log = log or (lambda _t: None)
    report: dict[str, list] = {"sorted": [], "still": [], "errors": []}
    if lib.root is None:
        return report
    if pending_sort(lib.root):
        report["errors"] += recover_sort(lib.root, log)
        if report["errors"]:
            return report
    todo = _sort_candidates(lib)
    progress(0, len(todo))
    for i, path in enumerate(todo, start=1):
        if not in_order(path):  # conferido agora: ordenar uma subpasta muda a ordem da pasta de cima
            try:
                ok = sort_folder(path, log)
                (report["sorted"] if ok else report["still"]).append(path)
                log(f"{'↕' if ok else '!'} {path}")
            except Exception as exc:  # noqa: BLE001
                report["errors"].append(f"{path}: {exc}")
                log(f"ERRO {path}: {exc}")
                break  # o cartao pode ter saido: para aqui
        progress(i, len(todo))
    return report


__all__ = ["CROP_FILE_NAME", "MAP_FILE_NAME", "MAX_COVERS_DIR", "MAX_ENTRIES_DIR", "RECOMMENDED_GAMES", "ROM_EXTS",
           "Change", "ConvertCache", "Folder", "FolderWarning", "Game", "Library", "Move", "ORGANIZE_MODES", "apply_organize", "organize_group", "plan_organize", "all_sd_covers", "app_data_dir",
           "apply_write", "build_library", "can_sort", "filesystem", "folders_to_sort", "in_order", "pending_sort", "recover_sort", "sort_card", "sort_folder", "clear_manual", "cover_name_for", "crop_for", "fix_short_name", "fixed_rom_name", "delete_covers", "folder_entries",
           "is_short_name", "looks_like_everdrive", "prepare_write", "read_crops", "read_sd_cover", "rematch", "save_crop",
           "scan_card", "scan_images", "set_manual", "suggest_covers"]
