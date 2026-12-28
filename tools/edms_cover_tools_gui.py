"""EDMS Cover Tools: capas para o EverDrive Master System.

Le o cartao SD, lista os jogos com a capa de cada um, mostra a capa como vai
aparecer no Master System, busca capas online ou numa pasta do computador e
grava os arquivos .cov ao lado de cada ROM. Tambem instala a firmware de capas.
"""

from __future__ import annotations

import ctypes
import json
import math
import os
import queue
import subprocess
import sys
import threading
import traceback
import webbrowser
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Callable

import tkinter as tk
import tkinter.font as tkfont
from tkinter import filedialog, messagebox, ttk

from PIL import Image, ImageDraw, ImageTk

import edms_engine as eng
import edms_firmware as fwm
import edms_menu_preview as menu
import edms_online as online
import ms_cov
from edms_lang import LANGUAGES, TEXT

APP_NAME = "EDMS Cover Tools"
APP_VERSION = "1.1"
LINKS = [
    ("Instagram", "https://instagram.com/tavinho.games"),
    ("YouTube", "https://youtube.com/@tavinho-games"),
    ("GitHub", "https://github.com/Guga-Tavinho/capas-everdrive-master"),
]


# ---------------------------------------------------------------------------
# Aparencia (a mesma da EDMD Cover Tools)


class Theme:
    Sidebar = "#1c1f26"
    SidebarHover = "#2c303a"
    SidebarActive = "#343a48"
    SidebarText = "#d6dae2"
    SidebarMuted = "#848b99"
    Accent = "#007acc"
    AccentDark = "#0060a8"
    PageBack = "#fafafb"
    Card = "#ffffff"
    Border = "#e2e4e9"
    Text = "#1e2128"
    Muted = "#646a76"
    LogBack = "#181a1f"
    LogText = "#cdd2da"
    Success = "#1e8449"
    Warning = "#b9770e"
    Error = "#c0392b"
    ThumbBack = "#24272e"
    Banner = "#e8f1fb"
    Button = "#e9ecf1"
    ButtonHover = "#dde1e8"


def resource_path(name: str) -> Path:
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base / name


class Settings:
    def __init__(self) -> None:
        self.path = eng.app_data_dir() / "settings.json"
        try:
            self.data = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(self.data, dict):
                self.data = {}
        except (OSError, json.JSONDecodeError):
            self.data = {}

    def get(self, key: str, default=None):
        return self.data.get(key, default)

    def set(self, key: str, value) -> None:
        if self.data.get(key) == value:
            return
        self.data[key] = value
        try:
            self.path.write_text(json.dumps(self.data, indent=2, ensure_ascii=False), encoding="utf-8")
        except OSError:
            pass


def windows_language() -> str:
    try:
        lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF
        return {0x16: "pt", 0x0A: "es"}.get(lang_id, "en")
    except Exception:
        return "pt"


def removable_drives() -> list[str]:
    drives: list[str] = []
    try:
        k32 = ctypes.windll.kernel32
        old = k32.SetErrorMode(1)  # sem janela "insira um disco"
        try:
            mask = k32.GetLogicalDrives()
            for i in range(26):
                if not (mask >> i) & 1:
                    continue
                root = f"{chr(65 + i)}:\\"
                if k32.GetDriveTypeW(root) == 2 and os.path.isdir(root):
                    drives.append(root)
        finally:
            k32.SetErrorMode(old)
    except Exception:
        pass
    return drives


def open_path(path: Path) -> None:
    try:
        os.startfile(str(path))  # type: ignore[attr-defined]
    except Exception:
        subprocess.Popen(["explorer", str(path)])


def show_in_explorer(path: Path) -> None:
    subprocess.Popen(["explorer", "/select,", str(path)])


def fit_image(img: Image.Image, width: int, height: int, nearest: bool = False) -> Image.Image:
    """Ajusta a imagem ao espaco, mantendo a proporcao. Com `nearest` (pixel art, como o
    menu do console), amplia antes por um fator inteiro com pixels nitidos e so depois
    reduz suavemente ao tamanho exato: preenche o espaco sem borrar os pixels."""
    scale = min(width / img.width, height / img.height)
    size = (max(1, round(img.width * scale)), max(1, round(img.height * scale)))
    if nearest and scale > 1:
        k = math.ceil(scale)
        img = img.resize((img.width * k, img.height * k), Image.Resampling.NEAREST)
        if img.size == size:
            return img
    return img.resize(size, Image.Resampling.LANCZOS)


def crop_image(img: Image.Image, crop: eng.Crop | None) -> Image.Image:
    left, top, right, bottom = crop or ms_cov.auto_crop(img.width, img.height)
    return img.crop((round(left * img.width), round(top * img.height), round(right * img.width), round(bottom * img.height)))


def open_cover_image(path: Path) -> Image.Image:
    """A imagem de uma capa: PNG/JPG como esta, .cov como o console mostra."""
    if path.suffix.lower() == ".cov":
        return ms_cov.decode_file(path)
    with Image.open(path) as im:
        return im.convert("RGB")


# ---------------------------------------------------------------------------
# Botao plano e area de previa


class FlatButton(tk.Label):
    KINDS = {
        "accent": (Theme.Accent, "#ffffff", Theme.AccentDark),
        "normal": (Theme.Button, Theme.Text, Theme.ButtonHover),
        "nav": (Theme.Sidebar, Theme.SidebarText, Theme.SidebarHover),
        "lang": (Theme.SidebarHover, Theme.SidebarText, Theme.SidebarActive),
        "seg": (Theme.Button, Theme.Text, Theme.ButtonHover),
        "link": (Theme.Sidebar, Theme.SidebarMuted, Theme.Sidebar),
    }

    def __init__(self, master, text: str, command: Callable[[], None] | None = None, kind: str = "normal", font=None, anchor="center", padx=14, pady=6, **kw) -> None:
        self.kind = kind
        self.bg, self.fg, self.hover = self.KINDS[kind]
        self.command = command
        self.enabled = True
        self.active = False
        super().__init__(master, text=text, bg=self.bg, fg=self.fg, cursor="hand2", font=font, anchor=anchor, padx=padx, pady=pady, **kw)
        self.bind("<Enter>", self._enter)
        self.bind("<Leave>", self._leave)
        self.bind("<ButtonRelease-1>", self._click)

    def _colors(self, hover: bool = False) -> tuple[str, str]:
        if not self.enabled:
            return ("#a0aab6" if self.kind == "accent" else Theme.Button, "#ffffff" if self.kind == "accent" else "#9aa0aa")
        if self.active:
            if self.kind == "nav":
                return Theme.SidebarActive, "#ffffff"
            if self.kind in ("lang", "seg"):
                return Theme.Accent, "#ffffff"
        if self.kind == "link":
            return self.bg, ("#ffffff" if hover else self.fg)
        return (self.hover if hover else self.bg), self.fg

    def _apply(self, hover: bool = False) -> None:
        bg, fg = self._colors(hover)
        self.configure(bg=bg, fg=fg)

    def _enter(self, _e=None) -> None:
        if self.enabled:
            self._apply(True)

    def _leave(self, _e=None) -> None:
        self._apply(False)

    def _click(self, e=None) -> None:
        if not self.enabled or self.command is None:
            return
        if e is not None and not (0 <= e.x < self.winfo_width() and 0 <= e.y < self.winfo_height()):
            return
        self.command()

    def set_enabled(self, enabled: bool) -> None:
        self.enabled = enabled
        self.configure(cursor="hand2" if enabled else "arrow")
        self._apply()

    def set_active(self, active: bool) -> None:
        self.active = active
        self._apply()


class PreviewCanvas(tk.Canvas):
    """Area escura que mostra uma imagem ajustada ao espaco disponivel."""

    def __init__(self, master, width: int, height: int, **kw) -> None:
        super().__init__(master, width=width, height=height, bg=Theme.ThumbBack, highlightthickness=0, **kw)
        self.src: Image.Image | None = None
        self.nearest = False
        self.message = ""
        self.photo = None
        self.bind("<Configure>", lambda _e: self.render())

    def show_image(self, img: Image.Image | None, nearest: bool, empty_text: str = "") -> None:
        self.src, self.nearest, self.message = img, nearest, empty_text
        self.render()

    def show_text(self, text: str) -> None:
        self.src, self.message = None, text
        self.render()

    def render(self) -> None:
        self.delete("all")
        w, h = max(1, self.winfo_width()), max(1, self.winfo_height())
        if self.src is None:
            if self.message:
                self.create_text(w // 2, h // 2, text=self.message, fill="#8a909c", width=max(50, w - 20), justify="center")
            return
        img = fit_image(self.src, w - 4, h - 4, nearest=self.nearest)
        self.photo = ImageTk.PhotoImage(img)
        self.create_image(w // 2, h // 2, image=self.photo)


# ---------------------------------------------------------------------------
# Aplicativo


FILTERS = ["filter_all", "filter_with", "filter_without", "filter_manual", "filter_new", "filter_short", "filter_sd"]
VIEWS = ("ed", "orig")


class App:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.settings = Settings()
        self.lang = self.settings.get("language") or windows_language()
        if self.lang not in TEXT:
            self.lang = "pt"
        self.scale = max(1.0, root.winfo_fpixels("1i") / 96.0)
        self.cache = eng.ConvertCache()
        self.pool = ThreadPoolExecutor(max_workers=2)
        self.thumb_pool = ThreadPoolExecutor(max_workers=2)
        self.uiq: queue.Queue = queue.Queue()
        self.lib = eng.Library()
        self.busy = False
        self.scan_gen = 0
        self.preview_token = 0
        self.preview_after: str | None = None
        self.selected: eng.Game | None = None
        self.view_mode = self.settings.get("view", "ed")
        if self.view_mode not in VIEWS:
            self.view_mode = "ed"
        self.preview_image: Image.Image | None = None
        self.preview_nearest = True
        self.sd_same: bool | None = None
        self.online: list[online.OnlineCover] | None = None
        self.online_source = ""
        self.online_loading = False
        self.fw: fwm.Firmware | None = None
        self.fw_source = ""
        self.fw_error = ""
        self.fw_loading = False
        self.thumbs: dict = {}
        self.thumb_pending: set = set()
        self.key_items: dict = defaultdict(set)
        self.iid_game: dict[str, eng.Game] = {}
        self.log_buffer: list[tuple[str, str]] = []
        self.page = self.settings.get("page", "games")
        self.folder_names: list[str] = []

        self.tw, self.th = self.s(28), self.s(36)
        self.cw, self.ch = self.s(336), self.s(320)
        self.placeholder = ImageTk.PhotoImage(self._placeholder_image(self.tw, self.th))

        self.rom_var = tk.StringVar(value=self.settings.get("rom_dir", ""))
        self.library_dir = eng.app_data_dir() / "capas"
        self.library_dir.mkdir(parents=True, exist_ok=True)
        self.report_var = tk.StringVar(value=self.settings.get("report_dir", str(eng.app_data_dir() / "relatorios")))
        self.variants_var = tk.BooleanVar(value=self.settings.get("variants", True))
        self.backup_var = tk.BooleanVar(value=self.settings.get("backup", True))
        self.sort_var = tk.BooleanVar(value=self.settings.get("sort_alpha", True))
        self.card_fs = ""
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *_: self._schedule_refresh())
        self._refresh_after: str | None = None

        self._setup_fonts_and_style()
        self.build_ui()
        self._poll()
        self.root.after(50, self._startup)

    # ----- utilidades ------------------------------------------------------

    def s(self, value: float) -> int:
        return int(round(value * self.scale))

    def t(self, key: str, **kw) -> str:
        text = TEXT[self.lang][key]
        return text.format(**kw) if kw else text

    def post(self, fn: Callable, *args) -> None:
        self.uiq.put((fn, args))

    def _poll(self) -> None:
        try:
            for _ in range(200):
                fn, args = self.uiq.get_nowait()
                try:
                    fn(*args)
                except Exception:
                    traceback.print_exc()
        except queue.Empty:
            pass
        self.root.after(30, self._poll)

    def _placeholder_image(self, w: int, h: int, label: str = "MS") -> Image.Image:
        img = Image.new("RGB", (w, h), Theme.ThumbBack)
        d = ImageDraw.Draw(img)
        d.rectangle((0, 0, w - 1, h - 1), outline="#3a3e48")
        try:
            box = d.textbbox((0, 0), label)
            d.text(((w - (box[2] - box[0])) / 2, (h - (box[3] - box[1])) / 2 - 1), label, fill="#6e7480")
        except Exception:
            pass
        return img

    def _setup_fonts_and_style(self) -> None:
        self.f_base = tkfont.Font(family="Segoe UI", size=10)
        self.f_small = tkfont.Font(family="Segoe UI", size=9)
        self.f_title = tkfont.Font(family="Segoe UI Semibold", size=16)
        self.f_brand = tkfont.Font(family="Segoe UI Semibold", size=13)
        self.f_section = tkfont.Font(family="Segoe UI Semibold", size=8)
        self.f_bold = tkfont.Font(family="Segoe UI Semibold", size=10)
        self.f_game = tkfont.Font(family="Segoe UI Semibold", size=12)
        self.f_mono = tkfont.Font(family="Consolas", size=9)
        self.root.option_add("*Font", self.f_base)

        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(".", font=self.f_base, background=Theme.PageBack, foreground=Theme.Text)
        style.configure("Treeview", rowheight=self.th + self.s(6), background=Theme.Card, fieldbackground=Theme.Card, bordercolor=Theme.Border, borderwidth=0, font=self.f_base)
        style.configure("Plain.Treeview", rowheight=self.s(24))
        style.configure("Treeview.Heading", font=self.f_section, background="#f1f2f5", foreground=Theme.Muted, relief="flat", bordercolor=Theme.Border, padding=(self.s(6), self.s(5)))
        style.map("Treeview.Heading", background=[("active", "#e7e9ee")])
        style.map("Treeview", background=[("selected", Theme.Accent)], foreground=[("selected", "#ffffff")])
        style.configure("TEntry", padding=self.s(4), fieldbackground=Theme.Card, bordercolor="#cfd3da", lightcolor="#cfd3da")
        style.configure("TCombobox", padding=self.s(3), fieldbackground=Theme.Card, bordercolor="#cfd3da", lightcolor="#cfd3da", arrowsize=self.s(13))
        style.map("TCombobox", fieldbackground=[("readonly", Theme.Card)], selectbackground=[("readonly", Theme.Card)], selectforeground=[("readonly", Theme.Text)])
        style.configure("TCheckbutton", background=Theme.PageBack, font=self.f_base)
        style.configure("Card.TCheckbutton", background=Theme.Card, font=self.f_base)
        style.configure("TRadiobutton", background=Theme.PageBack, font=self.f_base)
        style.configure("Banner.Horizontal.TProgressbar", troughcolor="#d3e2f3", background=Theme.Accent, bordercolor=Theme.Banner, lightcolor=Theme.Accent, darkcolor=Theme.Accent, thickness=self.s(10))
        style.configure("Vertical.TScrollbar", background="#e3e6eb", troughcolor=Theme.Card, bordercolor=Theme.Card, arrowcolor=Theme.Muted, gripcount=0)

    # ----- caminhos ----------------------------------------------------------

    def rom_root(self) -> Path | None:
        value = self.rom_var.get().strip().strip('"')
        return Path(value) if value and Path(value).is_dir() else None

    def cover_dir(self) -> Path:
        """Onde ficam as capas encontradas (localmente ou online) e as escolhas manuais."""
        self.library_dir.mkdir(parents=True, exist_ok=True)
        return self.library_dir

    def map_path(self) -> Path:
        return self.cover_dir() / eng.MAP_FILE_NAME

    def crop_path(self) -> Path:
        return self.cover_dir() / eng.CROP_FILE_NAME

    def report_root(self) -> Path:
        return Path(self.report_var.get().strip() or (eng.app_data_dir() / "relatorios"))

    # ----- montagem da janela ---------------------------------------------

    def build_ui(self) -> None:
        # Widgets de paginas que ainda nao foram montadas de novo nao podem ser usados.
        for name in ("b_write_all", "ftree", "fw_info"):
            self.__dict__.pop(name, None)
        for child in self.root.winfo_children():
            if not isinstance(child, tk.Toplevel):
                child.destroy()
        self.root.title(f"{APP_NAME} {APP_VERSION}")
        self.root.configure(bg=Theme.PageBack)
        self.nav_buttons: dict[str, FlatButton] = {}
        self.pages: dict[str, tk.Frame] = {}

        self._build_sidebar()
        main = tk.Frame(self.root, bg=Theme.PageBack)
        main.pack(side="left", fill="both", expand=True)
        self._build_topbar(main)
        self._build_banner(main)

        split = tk.PanedWindow(main, orient="vertical", bg=Theme.Border, sashwidth=self.s(5), bd=0, showhandle=False)
        split.pack(fill="both", expand=True)
        host = tk.Frame(split, bg=Theme.PageBack)
        host.grid_rowconfigure(0, weight=1)
        host.grid_columnconfigure(0, weight=1)
        log = self._build_log(split)
        split.add(host, stretch="always", minsize=self.s(380))
        split.add(log, stretch="never", height=self.s(96), minsize=self.s(50))

        self._build_games_page(host)
        self._build_write_page(host)
        self._build_firmware_page(host)
        self._build_about_page(host)
        self.show_page(self.page if self.page in self.pages else "games")
        for level, text in self.log_buffer:
            self._log_insert(text, level)

    def _build_sidebar(self) -> None:
        bar = tk.Frame(self.root, bg=Theme.Sidebar, width=self.s(232))
        bar.pack(side="left", fill="y")
        bar.pack_propagate(False)

        brand = tk.Frame(bar, bg=Theme.Sidebar)
        brand.pack(fill="x", padx=self.s(18), pady=(self.s(20), self.s(18)))
        tk.Label(brand, text=APP_NAME, bg=Theme.Sidebar, fg="#ffffff", font=self.f_brand, anchor="w").pack(fill="x")
        tk.Label(brand, text=self.t("app_sub"), bg=Theme.Sidebar, fg=Theme.SidebarMuted, font=self.f_small, anchor="w", justify="left", wraplength=self.s(196)).pack(fill="x")

        def group(text: str) -> None:
            tk.Label(bar, text=text, bg=Theme.Sidebar, fg=Theme.SidebarMuted, font=self.f_section, anchor="w").pack(fill="x", padx=self.s(18), pady=(self.s(10), self.s(4)))

        def nav(page: str, key: str) -> None:
            b = FlatButton(bar, "   " + self.t(key), lambda: self.show_page(page), kind="nav", anchor="w", pady=self.s(8), font=self.f_base)
            b.pack(fill="x", padx=self.s(6), pady=1)
            self.nav_buttons[page] = b

        group(self.t("nav_group_main"))
        nav("games", "nav_games")
        nav("write", "nav_write")
        nav("firmware", "nav_firmware")
        group(self.t("nav_group_other"))
        nav("about", "nav_about")

        bottom = tk.Frame(bar, bg=Theme.Sidebar)
        bottom.pack(side="bottom", fill="x", padx=self.s(14), pady=self.s(14))
        tk.Label(bottom, text=self.t("language"), bg=Theme.Sidebar, fg=Theme.SidebarMuted, font=self.f_section, anchor="w").pack(fill="x", pady=(0, self.s(4)))
        langs = tk.Frame(bottom, bg=Theme.Sidebar)
        langs.pack(fill="x")
        for code, label in LANGUAGES.items():
            b = FlatButton(langs, label, lambda c=code: self.set_language(c), kind="lang", font=self.f_small, padx=self.s(6), pady=self.s(4))
            b.set_active(code == self.lang)
            b.pack(side="left", expand=True, fill="x", padx=1)
        links = tk.Frame(bottom, bg=Theme.Sidebar)
        links.pack(fill="x", pady=(self.s(12), 0))
        for name, url in LINKS:
            FlatButton(links, name, lambda u=url: self.open_url(u), kind="link", font=self.f_small, padx=0, pady=0).pack(side="left", padx=(0, self.s(12)))
        tk.Label(bottom, text="Tavinho Games  ·  " + self.t("version", v=APP_VERSION), bg=Theme.Sidebar, fg=Theme.SidebarMuted, font=self.f_small, anchor="w").pack(fill="x", pady=(self.s(8), 0))

    def _build_topbar(self, parent: tk.Frame) -> None:
        top = tk.Frame(parent, bg=Theme.Card)
        top.pack(fill="x")
        tk.Frame(parent, bg=Theme.Border, height=1).pack(fill="x")
        grid = tk.Frame(top, bg=Theme.Card)
        grid.pack(fill="x", padx=self.s(18), pady=self.s(10))
        grid.grid_columnconfigure(1, weight=1)

        tk.Label(grid, text=self.t("rom_root"), bg=Theme.Card, fg=Theme.Muted, font=self.f_bold).grid(row=0, column=0, sticky="w", padx=(0, self.s(12)))
        self.rom_combo = ttk.Combobox(grid, textvariable=self.rom_var, values=removable_drives())
        self.rom_combo.grid(row=0, column=1, sticky="ew", pady=self.s(3))
        self.rom_combo.bind("<<ComboboxSelected>>", lambda _e: self.on_paths_changed())
        self.rom_combo.bind("<Return>", lambda _e: self.on_paths_changed())
        self.rom_combo.bind("<Button-1>", lambda _e: self.rom_combo.configure(values=removable_drives()), add="+")
        FlatButton(grid, self.t("browse"), lambda: self.choose_dir(self.rom_var, self.on_paths_changed)).grid(row=0, column=2, padx=(self.s(8), 0))
        FlatButton(grid, "⟳  " + self.t("refresh"), self.rescan).grid(row=0, column=3, padx=(self.s(6), 0))
        self.top_status = tk.Label(grid, text="", bg=Theme.Card, fg=Theme.Success, font=self.f_small, anchor="w")
        self.top_status.grid(row=0, column=4, sticky="w", padx=(self.s(10), 0))

    def _build_banner(self, parent: tk.Frame) -> None:
        self.banner = tk.Frame(parent, bg=Theme.Banner)
        inner = tk.Frame(self.banner, bg=Theme.Banner)
        inner.pack(fill="x", padx=self.s(18), pady=self.s(8))
        inner.grid_columnconfigure(1, weight=1)
        self.banner_text = tk.Label(inner, text="", bg=Theme.Banner, fg=Theme.Text, font=self.f_bold, anchor="w", width=34)
        self.banner_text.grid(row=0, column=0, sticky="w")
        self.banner_bar = ttk.Progressbar(inner, style="Banner.Horizontal.TProgressbar", maximum=100)
        self.banner_bar.grid(row=0, column=1, sticky="ew", padx=self.s(12))
        self.banner_pct = tk.Label(inner, text="", bg=Theme.Banner, fg=Theme.AccentDark, font=self.f_game, width=5, anchor="e")
        self.banner_pct.grid(row=0, column=2)
        self.banner_anchor = parent.winfo_children()[1]  # linha abaixo do topo

    def _build_log(self, parent) -> tk.Frame:
        frame = tk.Frame(parent, bg=Theme.LogBack)
        head = tk.Frame(frame, bg=Theme.LogBack)
        head.pack(fill="x", padx=self.s(14), pady=(self.s(6), 0))
        tk.Label(head, text=self.t("log").upper(), bg=Theme.LogBack, fg=Theme.SidebarMuted, font=self.f_section).pack(side="left")
        clear = tk.Label(head, text=self.t("clear"), bg=Theme.LogBack, fg=Theme.SidebarMuted, font=self.f_small, cursor="hand2")
        clear.pack(side="right")
        clear.bind("<Button-1>", lambda _e: self.clear_log())
        self.log_text = tk.Text(frame, bg=Theme.LogBack, fg=Theme.LogText, font=self.f_mono, bd=0, highlightthickness=0, wrap="word", height=5, padx=self.s(14), pady=self.s(4), insertbackground=Theme.LogText)
        self.log_text.pack(fill="both", expand=True)
        self.log_text.tag_configure("ok", foreground="#7fd69b")
        self.log_text.tag_configure("warn", foreground="#f0c36a")
        self.log_text.tag_configure("error", foreground="#ff8a7a")
        self.log_text.configure(state="disabled")
        return frame

    def _page(self, parent: tk.Frame, key: str, title: str, subtitle: str = "") -> tk.Frame:
        page = tk.Frame(parent, bg=Theme.PageBack)
        page.grid(row=0, column=0, sticky="nsew")
        head = tk.Frame(page, bg=Theme.PageBack)
        head.pack(fill="x", padx=self.s(22), pady=(self.s(16), self.s(8)))
        tk.Label(head, text=title, bg=Theme.PageBack, fg=Theme.Text, font=self.f_title, anchor="w").pack(fill="x")
        sub = tk.Label(head, text=subtitle, bg=Theme.PageBack, fg=Theme.Muted, anchor="w", justify="left")
        sub.pack(fill="x")
        page.subtitle = sub  # type: ignore[attr-defined]
        page.head = head  # type: ignore[attr-defined]
        self.pages[key] = page
        return page

    def _section(self, parent: tk.Frame, title: str, fill_y: bool = False) -> tk.Frame:
        tk.Label(parent, text=title, bg=Theme.PageBack, fg=Theme.Muted, font=self.f_section, anchor="w").pack(fill="x", pady=(self.s(12), self.s(4)))
        outer = tk.Frame(parent, bg=Theme.Border)
        outer.pack(fill="both" if fill_y else "x", expand=fill_y)
        card = tk.Frame(outer, bg=Theme.Card)
        card.pack(fill="both", expand=True, padx=1, pady=1)
        inner = tk.Frame(card, bg=Theme.Card)
        inner.pack(fill="both", expand=True, padx=self.s(16), pady=self.s(12))
        return inner

    def _wrap_label(self, parent, text: str, **kw) -> tk.Label:
        lbl = tk.Label(parent, text=text, bg=kw.pop("bg", Theme.Card), fg=kw.pop("fg", Theme.Text), justify="left", anchor="nw", **kw)
        lbl.bind("<Configure>", lambda e, l=lbl: l.configure(wraplength=max(200, e.width - self.s(8))))
        return lbl

    # ----- pagina: meus jogos ---------------------------------------------

    def _build_games_page(self, host: tk.Frame) -> None:
        page = self._page(host, "games", self.t("games_title"))
        self.games_sub = page.subtitle  # type: ignore[attr-defined]

        tools = tk.Frame(page, bg=Theme.PageBack)
        tools.pack(fill="x", padx=self.s(22), pady=(0, self.s(8)))
        tk.Label(tools, text=self.t("search"), bg=Theme.PageBack, fg=Theme.Muted).pack(side="left")
        ttk.Entry(tools, textvariable=self.search_var, width=30).pack(side="left", padx=(self.s(6), self.s(12)))
        self.filter_combo = ttk.Combobox(tools, state="readonly", width=30, values=[self.t(k) for k in FILTERS])
        self.filter_combo.current(min(self.settings.get("filter", 0), len(FILTERS) - 1))
        self.filter_combo.pack(side="left", padx=(0, self.s(8)))
        self.filter_combo.bind("<<ComboboxSelected>>", lambda _e: (self.settings.set("filter", self.filter_combo.current()), self.refresh_games()))
        self.folder_combo = ttk.Combobox(tools, state="readonly", width=22, values=[self.t("folder_all")])
        self.folder_combo.current(0)
        self.folder_combo.pack(side="left")
        self.folder_combo.bind("<<ComboboxSelected>>", lambda _e: self.refresh_games())
        self.b_export = FlatButton(tools, self.t("export_nocover"), self.action_export_nocover)
        self.b_export.pack(side="left", padx=(self.s(8), 0))

        actions = tk.Frame(page.head, bg=Theme.PageBack)  # type: ignore[attr-defined]
        actions.place(relx=1.0, rely=0.5, anchor="e")
        self.b_local_bulk = FlatButton(actions, self.t("local_bulk"), self.action_local_bulk)
        self.b_local_bulk.pack(side="left")
        self.b_online_bulk = FlatButton(actions, self.t("online_bulk"), self.action_online_bulk)
        self.b_online_bulk.pack(side="left", padx=(self.s(6), 0))
        self.b_delete_all = FlatButton(actions, self.t("delete_all"), self.action_delete_all)
        self.b_delete_all.pack(side="left", padx=(self.s(6), 0))

        body = tk.Frame(page, bg=Theme.PageBack)
        body.pack(fill="both", expand=True, padx=self.s(22), pady=(0, self.s(14)))
        body.grid_rowconfigure(0, weight=1)
        body.grid_columnconfigure(0, weight=1)

        list_frame = tk.Frame(body, bg=Theme.Border, bd=0)
        list_frame.grid(row=0, column=0, sticky="nsew")
        list_inner = tk.Frame(list_frame, bg=Theme.Card)
        list_inner.pack(fill="both", expand=True, padx=1, pady=1)
        self.tree = ttk.Treeview(list_inner, columns=("folder", "cover", "sd"), show="tree headings", selectmode="browse")
        self.tree.heading("#0", text=self.t("col_name"), anchor="w")
        self.tree.heading("folder", text=self.t("col_folder"), anchor="w")
        self.tree.heading("cover", text=self.t("col_cover"), anchor="w")
        self.tree.heading("sd", text=self.t("col_sd"), anchor="w")
        self.tree.column("#0", width=self.s(250), minwidth=self.s(160), stretch=True)
        self.tree.column("folder", width=self.s(80), stretch=False)
        self.tree.column("cover", width=self.s(130), stretch=False)
        self.tree.column("sd", width=self.s(76), stretch=False)
        self.tree.tag_configure("nocover", foreground=Theme.Muted)
        self.tree.tag_configure("short", foreground=Theme.Error)
        sb = ttk.Scrollbar(list_inner, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", lambda _e: self.on_game_selected())
        self.tree.bind("<Double-1>", lambda e: self.tree.identify_row(e.y) and self.action_choose())
        self.tree.bind("<Button-3>", self.on_game_context)

        self._build_details(body)

        self.game_menu = tk.Menu(self.root, tearoff=0)
        self.game_menu.add_command(label=self.t("choose_cover"), command=self.action_choose)  # 0
        self.game_menu.add_command(label=self.t("online_search"), command=self.action_online)  # 1
        self.game_menu.add_command(label=self.t("adjust_crop"), command=self.action_crop)  # 2
        self.game_menu.add_separator()  # 3
        self.game_menu.add_command(label=self.t("use_auto"), command=self.action_auto)  # 4
        self.game_menu.add_command(label=self.t("set_none"), command=self.action_none)  # 5
        self.game_menu.add_command(label=self.t("write_sd"), command=self.action_write)  # 6
        self.game_menu.add_command(label=self.t("fix_name"), command=self.action_fix_name)  # 7
        self.game_menu.add_separator()  # 8
        self.game_menu.add_command(label=self.t("ctx_open_rom"), command=lambda: self.selected and show_in_explorer(self.selected.rom))  # 9

    def _build_details(self, body: tk.Frame) -> None:
        outer = tk.Frame(body, bg=Theme.Border)
        outer.grid(row=0, column=1, sticky="ns", padx=(self.s(14), 0))
        card = tk.Frame(outer, bg=Theme.Card, width=self.cw + self.s(40))
        card.pack(fill="both", expand=True, padx=1, pady=1)
        card.pack_propagate(False)
        pad = self.s(20)
        wrap = self.cw + self.s(4)

        self.d_title = tk.Label(card, text=self.t("no_selection"), bg=Theme.Card, fg=Theme.Text, font=self.f_game, anchor="w", justify="left", wraplength=wrap)
        self.d_title.pack(fill="x", padx=pad, pady=(self.s(16), 0))
        self.d_path = tk.Label(card, text="", bg=Theme.Card, fg=Theme.Muted, font=self.f_small, anchor="w", justify="left", wraplength=wrap)
        self.d_path.pack(fill="x", padx=pad)

        seg = tk.Frame(card, bg=Theme.Card)
        seg.pack(fill="x", padx=pad, pady=(self.s(12), self.s(6)))
        self.seg_buttons: dict[str, FlatButton] = {}
        for mode, key in (("ed", "view_ed"), ("orig", "view_orig")):
            b = FlatButton(seg, self.t(key), lambda m=mode: self.set_view(m), kind="seg", font=self.f_small, padx=self.s(8), pady=self.s(4))
            b.pack(side="left", expand=True, fill="x", padx=(0, 1))
            self.seg_buttons[mode] = b
        self._update_seg()

        buttons = tk.Frame(card, bg=Theme.Card)
        buttons.pack(side="bottom", fill="x", padx=pad, pady=(self.s(8), self.s(16)))
        info = tk.Frame(card, bg=Theme.Card)
        info.pack(side="bottom", fill="x", padx=pad)
        self.d_cover = tk.Label(info, text="", bg=Theme.Card, fg=Theme.Text, anchor="w", justify="left", wraplength=wrap)
        self.d_cover.pack(fill="x", pady=(self.s(8), 0))
        self.d_source = tk.Label(info, text="", bg=Theme.Card, fg=Theme.Muted, font=self.f_small, anchor="w", justify="left", wraplength=wrap)
        self.d_source.pack(fill="x")
        self.d_folder = tk.Label(info, text="", bg=Theme.Card, fg=Theme.Muted, font=self.f_small, anchor="w", justify="left", wraplength=wrap)
        self.d_folder.pack(fill="x")
        self.d_sd = tk.Label(info, text="", bg=Theme.Card, fg=Theme.Muted, font=self.f_small, anchor="w", justify="left", wraplength=wrap)
        self.d_sd.pack(fill="x", pady=(self.s(2), 0))
        self.d_warn = tk.Label(info, text="", bg=Theme.Card, fg=Theme.Error, font=self.f_small, anchor="w", justify="left", wraplength=wrap)
        self.d_warn.pack(fill="x", pady=(self.s(2), 0))

        tk.Label(card, text=self.t("ed_hint"), bg=Theme.Card, fg=Theme.Muted, font=self.f_small, anchor="w").pack(side="bottom", fill="x", padx=pad, pady=(self.s(2), 0))
        self.canvas = PreviewCanvas(card, self.cw, self.cw * 3 // 4, cursor="hand2")  # 4:3 como a tela do console
        self.canvas.pack(fill="both", expand=True, padx=pad)
        self.canvas.bind("<Button-1>", lambda _e: self.open_zoom())

        buttons.grid_columnconfigure(0, weight=1, uniform="b")
        buttons.grid_columnconfigure(1, weight=1, uniform="b")
        self.b_choose = FlatButton(buttons, self.t("choose_cover"), self.action_choose, kind="accent", font=self.f_bold)
        self.b_choose.grid(row=0, column=0, sticky="ew", padx=(0, self.s(3)), pady=(0, self.s(6)))
        self.b_online = FlatButton(buttons, self.t("online_search"), self.action_online, kind="accent", font=self.f_bold)
        self.b_online.grid(row=0, column=1, sticky="ew", padx=(self.s(3), 0), pady=(0, self.s(6)))
        self.b_crop = FlatButton(buttons, self.t("adjust_crop"), self.action_crop)
        self.b_crop.grid(row=1, column=0, sticky="ew", padx=(0, self.s(3)), pady=(0, self.s(6)))
        self.b_show = FlatButton(buttons, self.t("show_file"), lambda: self.selected and self.selected.cover and show_in_explorer(self.selected.cover))
        self.b_show.grid(row=1, column=1, sticky="ew", padx=(self.s(3), 0), pady=(0, self.s(6)))
        self.b_auto = FlatButton(buttons, self.t("use_auto"), self.action_auto)
        self.b_auto.grid(row=2, column=0, sticky="ew", padx=(0, self.s(3)))
        self.b_none = FlatButton(buttons, self.t("set_none"), self.action_none)
        self.b_none.grid(row=2, column=1, sticky="ew", padx=(self.s(3), 0))
        self.b_fix = FlatButton(buttons, self.t("fix_name"), self.action_fix_name)
        self.b_fix.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(self.s(6), 0))
        self.b_write = FlatButton(buttons, self.t("write_sd"), self.action_write, kind="accent", font=self.f_bold)
        self.b_write.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(self.s(6), 0))
        self._update_detail_buttons()

    # ----- pagina: gravar no cartao -----------------------------------------

    def _build_write_page(self, host: tk.Frame) -> None:
        page = self._page(host, "write", self.t("write_title"), self.t("write_sub"))
        content = tk.Frame(page, bg=Theme.PageBack)
        content.pack(fill="both", expand=True, padx=self.s(22), pady=(0, self.s(14)))

        top = tk.Frame(content, bg=Theme.PageBack)
        top.pack(fill="x")
        top.grid_columnconfigure(0, weight=1, uniform="w")
        top.grid_columnconfigure(1, weight=1, uniform="w")
        left = tk.Frame(top, bg=Theme.PageBack)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, self.s(8)))
        right = tk.Frame(top, bg=Theme.PageBack)
        right.grid(row=0, column=1, sticky="nsew", padx=(self.s(8), 0))

        summary = self._section(left, self.t("sec_summary"))
        self.w_summary = tk.Label(summary, text="", bg=Theme.Card, fg=Theme.Text, justify="left", anchor="w")
        self.w_summary.pack(fill="x")
        self.w_summary.bind("<Configure>", lambda e: self.w_summary.configure(wraplength=max(1, e.width - 4)))
        row = tk.Frame(summary, bg=Theme.Card)
        row.pack(fill="x", pady=(self.s(10), 0))
        self.b_write_all = FlatButton(row, self.t("write_all"), self.action_write_all, kind="accent", font=self.f_bold, padx=self.s(22), pady=self.s(8))
        self.b_write_all.pack(side="left")
        FlatButton(row, self.t("open_card"), lambda: self.open_dir(self.rom_root()), pady=self.s(8)).pack(side="left", padx=(self.s(8), 0))

        opts = self._section(right, self.t("sec_options"))
        opts.grid_columnconfigure(1, weight=1)
        ttk.Checkbutton(opts, text=self.t("opt_backup"), variable=self.backup_var, style="Card.TCheckbutton", command=lambda: self.settings.set("backup", self.backup_var.get())).grid(row=0, column=0, columnspan=3, sticky="w")
        ttk.Checkbutton(opts, text=self.t("opt_variants"), variable=self.variants_var, style="Card.TCheckbutton", command=self.on_match_options).grid(row=1, column=0, columnspan=3, sticky="w", pady=(self.s(6), 0))
        ttk.Checkbutton(opts, text=self.t("opt_sort"), variable=self.sort_var, style="Card.TCheckbutton", command=self.on_sort_option).grid(row=2, column=0, columnspan=3, sticky="w", pady=(self.s(6), 0))
        tk.Label(opts, text=self.t("report_dir"), bg=Theme.Card, fg=Theme.Text, anchor="w").grid(row=3, column=0, sticky="w", padx=(0, self.s(10)), pady=(self.s(10), 0))
        ttk.Entry(opts, textvariable=self.report_var).grid(row=3, column=1, sticky="ew", pady=(self.s(10), 0))
        FlatButton(opts, self.t("open"), lambda: self.open_dir(self.report_root(), create=True)).grid(row=3, column=2, padx=(self.s(8), 0), pady=(self.s(10), 0))

        folders = self._section(content, self.t("sec_folders", covers=eng.MAX_COVERS_DIR, entries=eng.MAX_ENTRIES_DIR, rec=eng.RECOMMENDED_GAMES), fill_y=True)
        frame = tk.Frame(folders, bg=Theme.Border)
        frame.pack(fill="both", expand=True)
        inner = tk.Frame(frame, bg=Theme.Card)
        inner.pack(fill="both", expand=True, padx=1, pady=1)
        self.ftree = ttk.Treeview(inner, columns=("games", "covers", "entries", "state"), show="tree headings", selectmode="browse", style="Plain.Treeview")
        self.ftree.heading("#0", text=self.t("col_folder"), anchor="w")
        self.ftree.heading("games", text=self.t("col_games"), anchor="w")
        self.ftree.heading("covers", text=self.t("col_covers"), anchor="w")
        self.ftree.heading("entries", text=self.t("col_entries"), anchor="w")
        self.ftree.heading("state", text=self.t("col_state"), anchor="w")
        self.ftree.column("#0", width=self.s(240), stretch=True)
        self.ftree.column("games", width=self.s(70), stretch=False)
        self.ftree.column("covers", width=self.s(110), stretch=False)
        self.ftree.column("entries", width=self.s(110), stretch=False)
        self.ftree.column("state", width=self.s(360), stretch=True)
        self.ftree.tag_configure("error", foreground=Theme.Error)
        self.ftree.tag_configure("warn", foreground=Theme.Warning)
        fsb = ttk.Scrollbar(inner, orient="vertical", command=self.ftree.yview)
        self.ftree.configure(yscrollcommand=fsb.set)
        fsb.pack(side="right", fill="y")
        self.ftree.pack(side="left", fill="both", expand=True)
        self.ftree.bind("<Double-1>", lambda _e: self._folder_open_games())

        extra = tk.Frame(folders, bg=Theme.Card)
        extra.pack(side="bottom", fill="x", pady=(self.s(10), 0), before=frame)  # sempre visivel, a tabela encolhe
        self.w_short = tk.Label(extra, text="", bg=Theme.Card, fg=Theme.Text, anchor="w")
        self.w_short.grid(row=0, column=0, sticky="w")
        self.b_fix_all = FlatButton(extra, self.t("fix_all"), self.action_fix_all)
        self.b_fix_all.grid(row=0, column=1, sticky="w", padx=(self.s(10), 0))
        self.w_orphans = tk.Label(extra, text="", bg=Theme.Card, fg=Theme.Text, anchor="w")
        self.w_orphans.grid(row=1, column=0, sticky="w", pady=(self.s(6), 0))
        self.b_orphans = FlatButton(extra, self.t("orphans_delete"), self.action_delete_orphans)
        self.b_orphans.grid(row=1, column=1, sticky="w", padx=(self.s(10), 0), pady=(self.s(6), 0))
        self.w_organize = tk.Label(extra, text="", bg=Theme.Card, fg=Theme.Text, anchor="w")
        self.w_organize.grid(row=2, column=0, sticky="w", pady=(self.s(6), 0))
        self.b_organize = FlatButton(extra, self.t("organize"), self.action_organize)
        self.b_organize.grid(row=2, column=1, sticky="w", padx=(self.s(10), 0), pady=(self.s(6), 0))

    # ----- pagina: firmware -------------------------------------------------

    def _build_firmware_page(self, host: tk.Frame) -> None:
        page = self._page(host, "firmware", self.t("fw_title"), self.t("fw_sub"))
        content = tk.Frame(page, bg=Theme.PageBack)
        content.pack(fill="both", expand=True, padx=self.s(22))

        sec = self._section(content, self.t("fw_sec"))
        sec.grid_columnconfigure(1, weight=1)
        label = dict(bg=Theme.Card, fg=Theme.Muted, anchor="w")
        tk.Label(sec, text=self.t("fw_version"), **label).grid(row=0, column=0, sticky="nw", padx=(0, self.s(16)))
        self.fw_info = tk.Label(sec, text="", bg=Theme.Card, fg=Theme.Text, anchor="w", justify="left")
        self.fw_info.grid(row=0, column=1, sticky="w")
        tk.Label(sec, text=self.t("fw_card"), **label).grid(row=1, column=0, sticky="nw", pady=(self.s(8), 0))
        self.fw_card = tk.Label(sec, text="", bg=Theme.Card, fg=Theme.Text, anchor="w", justify="left")
        self.fw_card.grid(row=1, column=1, sticky="w", pady=(self.s(8), 0))
        self.fw_state = tk.Label(sec, text="", bg=Theme.Card, fg=Theme.Muted, font=self.f_small, anchor="w", justify="left")
        self.fw_state.grid(row=2, column=1, sticky="w")

        actions = tk.Frame(content, bg=Theme.PageBack)
        actions.pack(fill="x", pady=(self.s(16), 0))
        self.b_fw_install = FlatButton(actions, self.t("fw_install"), self.action_fw_install, kind="accent", font=self.f_bold, padx=self.s(26), pady=self.s(9))
        self.b_fw_install.pack(side="left")
        FlatButton(actions, self.t("open_card"), lambda: self.open_dir(self.rom_root()), pady=self.s(9)).pack(side="left", padx=(self.s(8), 0))
        FlatButton(actions, self.t("fw_check"), lambda: self.fw_load(force=True), pady=self.s(9)).pack(side="left", padx=(self.s(8), 0))
        FlatButton(actions, self.t("fw_open_page"), lambda: self.open_url(self.fw.page if self.fw and self.fw.page else fwm.RELEASES_URL), pady=self.s(9)).pack(side="left", padx=(self.s(8), 0))

        below = tk.Frame(content, bg=Theme.PageBack)
        below.pack(fill="x")
        below.grid_columnconfigure(0, weight=1)
        left, right = tk.Frame(below, bg=Theme.PageBack), tk.Frame(below, bg=Theme.PageBack)
        left.grid(row=0, column=0, sticky="new", padx=(0, self.s(14)))
        right.grid(row=0, column=1, sticky="ne")
        steps = self._section(left, self.t("fw_sec_after"))
        self._wrap_label(steps, self.t("fw_steps")).pack(fill="x")
        commands = self._section(right, self.t("fw_sec_commands"))
        for row, line in enumerate(self.t("fw_commands").split("\n")):
            keys, _, action = line.partition("|")
            tk.Label(commands, text=keys, bg=Theme.Card, fg=Theme.Text, font=self.f_bold, anchor="w", bd=0, pady=0).grid(row=row, column=0, sticky="w", padx=(0, self.s(16)))
            tk.Label(commands, text=action, bg=Theme.Card, fg=Theme.Text, anchor="w", bd=0, pady=0).grid(row=row, column=1, sticky="w")
        self._fw_refresh()

    def _fw_date(self, f: fwm.Firmware) -> str:
        y, m, d = (f.day.split("-") + ["", "", ""])[:3]
        return f.day if self.lang == "en" or not d else f"{d}/{m}/{y}"

    def fw_load(self, force: bool = False) -> None:
        if self.fw_loading or (self.fw is not None and not force):
            self._fw_refresh()
            return
        self.fw_loading = True
        self._fw_refresh()

        def work() -> None:
            try:
                found, source = fwm.fetch_firmware(eng.app_data_dir())
                self.post(done, found, source, None)
            except Exception as exc:  # noqa: BLE001
                self.post(done, None, "", exc)

        def done(found, source: str, error: Exception | None) -> None:
            self.fw_loading = False
            if found is None:
                self.fw_error = self._online_error_text(error) if error else ""
                self.log(self.fw_error, "error")
            else:
                self.fw, self.fw_source, self.fw_error = found, source, ""
            self._fw_refresh()

        threading.Thread(target=work, daemon=True).start()

    def fw_card_root(self) -> Path | None:
        root = self.rom_root()
        return fwm.card_root(root) if root else None

    def _fw_refresh(self) -> None:
        try:
            if not self.fw_info.winfo_exists():
                return
        except (AttributeError, tk.TclError):
            return
        f = self.fw
        if self.fw_loading:
            info, color = self.t("fw_loading"), Theme.Muted
        elif f is None:
            info, color = (self.fw_error, Theme.Error) if self.fw_error else ("", Theme.Muted)
        else:
            info = self.t("fw_info", release=f.release or f.tag, file=f.names, kb=max(1, (f.total_size + 1023) // 1024), date=self._fw_date(f))
            if self.fw_source in ("cache", "bundled"):
                info += "\n" + self.t("fw_from_" + self.fw_source)
            color = Theme.Text
        self.fw_info.configure(text=info, fg=color)
        sd = self.fw_card_root()
        self.fw_card.configure(text=str(sd) if sd else self.t("fw_no_card"), fg=Theme.Text if sd else Theme.Muted)
        state, scolor = "", Theme.Muted
        if f is not None and sd is not None:
            status = fwm.card_status(f, sd)
            state = self.t("fw_state_" + status, file=f.file)
            scolor = {"same": Theme.Success, "different": Theme.Warning}.get(status, Theme.Muted)
        self.fw_state.configure(text=state, fg=scolor)
        self.b_fw_install.set_enabled(f is not None and sd is not None and not self.busy and not self.fw_loading)

    def action_fw_install(self) -> None:
        f = self.fw
        if f is None or not self._guard():
            return
        sd = self.fw_card_root()
        if sd is None:
            messagebox.showwarning(APP_NAME, self.t("games_empty"))
            return
        if not messagebox.askyesno(APP_NAME, self.t("fw_confirm", file="\n".join(f.names.split(", ")), dir=sd)):
            return
        self._set_busy(True)
        self.show_banner(self.t("fw_downloading", file=f.file), 0)

        def progress(done: int, total: int) -> None:
            self.post(self.show_banner, self.t("fw_downloading", file=f.file), round(done * 100 / total) if total else None)

        reports = self.report_root()

        def work() -> None:
            try:
                local = fwm.download(f, eng.app_data_dir(), progress)
                self.post(self.show_banner, self.t("fw_copying"), None)
                self.post(done, fwm.install(f, local, sd, reports), None)
            except Exception as exc:  # noqa: BLE001
                self.post(done, None, exc)

        def done(result: dict | None, error: Exception | None) -> None:
            self._set_busy(False)
            self.hide_banner()
            if result is None:
                text = self.t("fw_failed", detail=self._online_error_text(error) if error else "")
                self.log(text, "error")
                messagebox.showerror(APP_NAME, text)
                return
            self.log(self.t("fw_log", file=f.names, dir=sd, sha=result["sha256"][:12]), "ok")
            text = self.t("fw_done_same" if result["status"] == "same" else "fw_done", file=f.file, dir=sd)
            if result["backup"] is not None:
                saved = self.t("fw_backup", dir=result["backup"])
                self.log(saved)
                text += "\n\n" + saved
            messagebox.showinfo(APP_NAME, text)

        threading.Thread(target=work, daemon=True).start()

    # ----- pagina: como funciona ------------------------------------------

    def _build_about_page(self, host: tk.Frame) -> None:
        page = self._page(host, "about", self.t("about_title"), self.t("about_sub"))
        canvas = tk.Canvas(page, bg=Theme.PageBack, highlightthickness=0)
        sb = ttk.Scrollbar(page, orient="vertical", command=canvas.yview)
        body = tk.Frame(canvas, bg=Theme.PageBack)
        win = canvas.create_window(0, 0, window=body, anchor="nw")
        body.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(win, width=e.width - self.s(44)))
        canvas.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        canvas.pack(fill="both", expand=True, padx=(self.s(22), 0))
        canvas.bind("<Enter>", lambda _e: canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-e.delta / 120), "units")))
        canvas.bind("<Leave>", lambda _e: canvas.unbind_all("<MouseWheel>"))
        for text in (self.t("about_steps"), self.t("about_rules")):
            outer = tk.Frame(body, bg=Theme.Border)
            outer.pack(fill="x", pady=(self.s(8), self.s(4)))
            lbl = tk.Label(outer, text=text, bg=Theme.Card, fg=Theme.Text, justify="left", anchor="nw", padx=self.s(18), pady=self.s(14))
            lbl.pack(fill="x", padx=1, pady=1)
            lbl.bind("<Configure>", lambda e, l=lbl: l.configure(wraplength=max(200, e.width - self.s(40))))
        tk.Label(body, text=self.t("credits").upper(), bg=Theme.PageBack, fg=Theme.Muted, font=self.f_section, anchor="w").pack(fill="x", pady=(self.s(14), self.s(4)))
        tk.Label(body, text="Tavinho Games", bg=Theme.PageBack, fg=Theme.Text, font=self.f_bold, anchor="w").pack(fill="x")
        for name, url in LINKS:
            row = tk.Frame(body, bg=Theme.PageBack)
            row.pack(fill="x")
            tk.Label(row, text=f"{name}:", bg=Theme.PageBack, fg=Theme.Muted, width=10, anchor="w").pack(side="left")
            link = tk.Label(row, text=url, bg=Theme.PageBack, fg=Theme.Accent, cursor="hand2", font=tkfont.Font(family="Segoe UI", size=10, underline=True))
            link.pack(side="left")
            link.bind("<Button-1>", lambda _e, u=url: self.open_url(u))
        tk.Label(body, text=self.t("thanks"), bg=Theme.PageBack, fg=Theme.Muted, anchor="w", justify="left").pack(fill="x", pady=(self.s(10), self.s(20)))

    # ----- navegacao e idioma ---------------------------------------------

    def show_page(self, page: str) -> None:
        self.page = page
        self.pages[page].tkraise()
        for key, b in self.nav_buttons.items():
            b.set_active(key == page)
        self.settings.set("page", page)
        if page == "write":
            self.refresh_folders()
        elif page == "firmware":
            self.fw_load()

    def set_language(self, code: str) -> None:
        if code == self.lang:
            return
        if self.busy:
            messagebox.showinfo(APP_NAME, self.t("busy"))
            return
        self.lang = code
        self.settings.set("language", code)
        self.build_ui()
        self._update_top_status()
        self._update_folder_combo()
        self.refresh_all()

    # ----- log e progresso -------------------------------------------------

    def log(self, text: str, level: str = "") -> None:
        self.log_buffer.append((level, text))
        del self.log_buffer[:-400]
        self._log_insert(text, level)

    def _log_insert(self, text: str, level: str) -> None:
        try:
            self.log_text.configure(state="normal")
            self.log_text.insert("end", text + "\n", (level,) if level else ())
            self.log_text.see("end")
            self.log_text.configure(state="disabled")
        except tk.TclError:
            pass

    def clear_log(self) -> None:
        self.log_buffer.clear()
        self.log_text.configure(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.configure(state="disabled")

    def show_banner(self, text: str, percent: int | None) -> None:
        if not self.banner.winfo_ismapped():
            self.banner.pack(fill="x", after=self.banner_anchor)
        self.banner_text.configure(text=text)
        if percent is None:
            self.banner_bar.configure(mode="indeterminate")
            self.banner_bar.start(12)
            self.banner_pct.configure(text="")
        else:
            self.banner_bar.stop()
            self.banner_bar.configure(mode="determinate", value=percent)
            self.banner_pct.configure(text=f"{percent}%")

    def hide_banner(self) -> None:
        self.banner_bar.stop()
        self.banner.pack_forget()

    # ----- arquivos e pastas ----------------------------------------------

    def choose_dir(self, var: tk.StringVar, then: Callable[[], None]) -> None:
        current = var.get().strip()
        selected = filedialog.askdirectory(parent=self.root, initialdir=current if current and Path(current).exists() else str(Path.home()))
        if selected:
            var.set(str(Path(selected)))
            then()

    def open_dir(self, path: Path | None, create: bool = False) -> None:
        if path is None:
            messagebox.showwarning(APP_NAME, self.t("games_empty"))
            return
        if create:
            path.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            messagebox.showwarning(APP_NAME, self.t("folder_missing", path=path))
            return
        open_path(path)

    def open_url(self, url: str) -> None:
        try:
            webbrowser.open(url)
        except Exception:
            messagebox.showerror(APP_NAME, self.t("open_link_error", url=url))

    # ----- varredura ---------------------------------------------------------

    def _startup(self) -> None:
        if not self.rom_root():
            for drive in removable_drives():
                if eng.looks_like_everdrive(drive):
                    self.rom_var.set(drive)
                    self.log(self.t("sd_detected", drive=drive), "ok")
                    break
        self.rescan()

    def on_paths_changed(self) -> None:
        self.settings.set("rom_dir", self.rom_var.get().strip())
        self.rescan()
        self._fw_refresh()

    def on_match_options(self) -> None:
        self.settings.set("variants", self.variants_var.get())
        eng.rematch(self.lib, self.variants_var.get())
        self.refresh_all()

    def on_sort_option(self) -> None:
        self.settings.set("sort_alpha", self.sort_var.get())
        if self.sort_var.get() and self.rom_root() is not None and not self.sort_possible():
            messagebox.showinfo(APP_NAME, self.t("sort_not_fat", fs=self.card_fs or "?"))
        self.refresh_folders()

    def sort_possible(self) -> bool:
        return self.card_fs.upper() in ("FAT", "FAT12", "FAT16", "FAT32")

    def sort_enabled(self) -> bool:
        """Ordenar o cartao depois de gravar/organizar: caixa marcada e cartao FAT."""
        return self.sort_var.get() and self.rom_root() is not None and self.sort_possible()

    def rescan(self) -> None:
        if self.busy:
            return
        self.scan_gen += 1
        gen = self.scan_gen
        rom, cover, map_path, crop_path, variants = self.rom_root(), self.cover_dir(), self.map_path(), self.crop_path(), self.variants_var.get()
        self.show_banner(self.t("scanning"), None)
        self.top_status.configure(text="")

        def work() -> None:
            try:
                lib = eng.build_library(rom, cover, map_path, crop_path, variants)
                fs = eng.filesystem(rom) if rom is not None else ""
                pending = eng.pending_sort(rom) if fs.upper().startswith("FAT") else []
                self.post(self._scan_done, gen, lib, None, fs, pending)
            except Exception as exc:  # noqa: BLE001
                traceback.print_exc()
                self.post(self._scan_done, gen, None, exc)

        threading.Thread(target=work, daemon=True).start()

    def _scan_done(self, gen: int, lib: eng.Library | None, error: Exception | None, fs: str = "", pending: list | None = None) -> None:
        if gen != self.scan_gen:
            return
        self.hide_banner()
        if error is not None or lib is None:
            self.log(str(error), "error")
            return
        self.card_fs = fs
        if pending and lib.root is not None:
            # Ordenacao anterior nao terminou (cartao tirado no meio): devolve os arquivos.
            self.log(self.t("sort_pending", n=len(pending)), "warn")
            if messagebox.askyesno(APP_NAME, self.t("sort_recover_confirm", list="\n".join(str(p) for p in pending[:8]))):
                errors = eng.recover_sort(lib.root, lambda t: self.log(t))
                for err in errors:
                    self.log(err, "error")
                if errors:
                    messagebox.showerror(APP_NAME, self.t("sort_recover_failed", n=len(errors)))
                else:
                    self.log(self.t("sort_recovered"), "ok")
                self.rescan()
                return
        previous = self.selected.rel if self.selected else None
        self.lib = lib
        self.selected = next((g for g in lib.games if g.rel == previous), None)
        on_sd = sum(1 for g in lib.games if g.on_sd)
        self.log(self.t("scan_done", games=len(lib.games), folders=sum(1 for f in lib.folders.values() if f.games), sd=on_sd, images=len(lib.images)), "ok")
        short = sum(1 for g in lib.games if g.short_name)
        if short:
            self.log(self.t("scan_short", n=short), "warn")
        if lib.map_errors:
            self.log(self.t("map_warning", n=len(lib.map_errors)), "warn")
            for err in lib.map_errors[:30]:
                self.log("  " + err, "warn")
        self._update_top_status()
        self._update_folder_combo()
        self.refresh_all()
        self._fw_refresh()

    def _update_top_status(self) -> None:
        root = self.rom_root()
        ok = root is not None and eng.looks_like_everdrive(root)
        self.top_status.configure(text="● EverDrive Master System" if ok else "", fg=Theme.Success)

    def folder_name(self, folder: eng.Folder) -> str:
        """Nome da pasta para mostrar: a subpasta, ou o nome da pasta escolhida no topo."""
        if folder.rel:
            return folder.rel
        root = self.lib.root
        return root.name if root is not None and root.name else self.t("folder_root")

    def _update_folder_combo(self) -> None:
        current = self.folder_combo.get()
        self.folder_names = [f.rel for f in sorted(self.lib.folders.values(), key=lambda f: f.rel.casefold()) if f.games]
        by_rel = {f.rel: f for f in self.lib.folders.values()}
        labels = [self.t("folder_all")] + [self.folder_name(by_rel[rel]) for rel in self.folder_names]
        self.folder_combo.configure(values=labels)
        self.folder_combo.current(labels.index(current) if current in labels else 0)

    # ----- listas ------------------------------------------------------------

    def refresh_all(self) -> None:
        self.refresh_games()
        self.refresh_folders()
        self.update_details()

    def _schedule_refresh(self) -> None:
        if self._refresh_after:
            self.root.after_cancel(self._refresh_after)
        self._refresh_after = self.root.after(180, self.refresh_games)

    def _source_text(self, g: eng.Game) -> str:
        if g.keeps_sd:
            return self.t("src_sd")
        return {"auto": self.t("src_auto"), "manual": self.t("src_manual"), "none": self.t("src_none")}.get(g.source, self.t("src_missing"))

    def _current_folder(self) -> str | None:
        idx = self.folder_combo.current()
        return self.folder_names[idx - 1] if idx > 0 and idx - 1 < len(self.folder_names) else None

    def _passes(self, g: eng.Game, mode: int, folder: str | None, words: list[str]) -> bool:
        if folder is not None and g.folder.rel != folder:
            return False
        if mode == 1 and not g.will_have_cover:
            return False
        if mode == 2 and g.will_have_cover:
            return False
        if mode == 3 and g.source not in ("manual", "none"):
            return False
        if mode == 4 and not (g.has_cover and not g.on_sd):
            return False
        if mode == 5 and not g.short_name:
            return False
        if mode == 6 and not g.on_sd:
            return False
        if words:
            name = g.rel.lower()
            if not all(w in name for w in words):
                return False
        return True

    def refresh_games(self) -> None:
        self._refresh_after = None
        tree = self.tree
        tree.delete(*tree.get_children())
        self.iid_game.clear()
        self.key_items.clear()
        mode = max(0, self.filter_combo.current())
        folder = self._current_folder()
        words = [w for w in self.search_var.get().lower().split() if w]
        select_iid = None
        for i, g in enumerate(self.lib.games):
            if not self._passes(g, mode, folder, words):
                continue
            iid = str(i)
            self.iid_game[iid] = g
            tags = ("short",) if g.short_name else (("nocover",) if not g.will_have_cover else ())
            key, loader = self._game_thumb(g)
            image = self._thumb(key, loader, iid) if key else self.placeholder
            tree.insert("", "end", iid=iid, text="  " + g.stem, image=image, tags=tags,
                        values=(g.folder.rel or "/", self._source_text(g), self.t("yes") if g.on_sd else self.t("no")))
            if self.selected is g:
                select_iid = iid
        if select_iid:
            tree.selection_set(select_iid)
            tree.see(select_iid)
        total = len(self.lib.games)
        with_cover = sum(1 for g in self.lib.games if g.will_have_cover)
        on_sd = sum(1 for g in self.lib.games if g.on_sd)
        if total == 0:
            self.games_sub.configure(text=self.t("games_empty") if self.rom_root() is None else self.t("games_none"))
        else:
            self.games_sub.configure(text=self.t("games_sub", total=total, with_cover=with_cover, without=total - with_cover, sd=on_sd))

    def refresh_folders(self) -> None:
        try:
            if not self.ftree.winfo_exists():
                return
        except (AttributeError, tk.TclError):
            return
        lib = self.lib
        self.ftree.delete(*self.ftree.get_children())
        pending_add = sum(1 for g in lib.games if g.cover is not None and not g.on_sd)
        pending_rem = sum(1 for g in lib.games if g.on_sd and g.source == "none")
        with_cover = sum(1 for g in lib.games if g.will_have_cover)
        self.w_summary.configure(text=self.t("write_summary", total=len(lib.games), with_cover=with_cover, on_sd=sum(1 for g in lib.games if g.on_sd),
                                             add=pending_add, rem=pending_rem, images=len(lib.images)))
        self.b_write_all.set_enabled(not self.busy and bool(lib.games) and self.rom_root() is not None)
        self.ftree_rel: dict[str, str] = {}
        for i, f in enumerate(sorted(lib.folders.values(), key=lambda f: f.rel.casefold())):
            if not f.games and not f.covers:
                continue
            covers_after, entries_after = lib.folder_after(f)
            notes, tag = [], ()
            if covers_after > eng.MAX_COVERS_DIR:
                notes.append(self.t("st_covers_over", n=covers_after - eng.MAX_COVERS_DIR, limit=eng.MAX_COVERS_DIR))
                tag = ("error",)
            if entries_after > eng.MAX_ENTRIES_DIR:
                notes.append(self.t("st_entries_over", limit=eng.MAX_ENTRIES_DIR))
                tag = ("error",)
            if not notes and f.games > eng.RECOMMENDED_GAMES:
                notes.append(self.t("st_slow", rec=eng.RECOMMENDED_GAMES))
                tag = ("warn",)
            if not f.ordered and self.sort_var.get() and self.sort_possible():
                notes.append(self.t("st_unsorted"))
                tag = tag or ("warn",)
            if not notes:
                notes.append(self.t("st_ok"))
            covers = f"{len(f.covers)}" if covers_after == len(f.covers) else f"{len(f.covers)} → {covers_after}"
            entries = f"{f.entries}" if entries_after == f.entries else f"{f.entries} → {entries_after}"
            self.ftree_rel[f"f{i}"] = f.rel
            self.ftree.insert("", "end", iid=f"f{i}", text="  " + self.folder_name(f), tags=tag,
                              values=(f.games, f"{covers} / {eng.MAX_COVERS_DIR}", f"{entries} / {eng.MAX_ENTRIES_DIR}", "  ".join(notes)))
        short = [g for g in lib.games if g.short_name]
        self.w_short.configure(text=self.t("short_summary", n=len(short)) if short else self.t("short_none"), fg=Theme.Error if short else Theme.Muted)
        self.b_fix_all.set_enabled(bool(short) and not self.busy)
        orphans = lib.orphans()
        self.w_orphans.configure(text=self.t("orphans_summary", n=len(orphans)) if orphans else self.t("orphans_none"), fg=Theme.Text if orphans else Theme.Muted)
        self.b_orphans.set_enabled(bool(orphans) and not self.busy)
        crowded = [f for f in lib.folders.values() if f.games > eng.RECOMMENDED_GAMES]
        self.w_organize.configure(text=self.t("organize_summary_many", n=len(crowded), rec=eng.RECOMMENDED_GAMES) if crowded else self.t("organize_summary"),
                                  fg=Theme.Error if crowded else Theme.Muted)
        self.b_organize.set_enabled(any(f.games for f in lib.folders.values()) and not self.busy)

    def _folder_open_games(self) -> None:
        sel = self.ftree.selection()
        if not sel:
            return
        rel = self.ftree_rel.get(sel[0])
        if rel in self.folder_names:
            self.folder_combo.current(self.folder_names.index(rel) + 1)
            self.show_page("games")
            self.refresh_games()

    def action_export_nocover(self) -> None:
        """Salva um .txt com o nome de cada jogo sem capa, um por linha (respeita a pasta e a busca)."""
        mode = FILTERS.index("filter_without")
        folder = self._current_folder()
        words = [w for w in self.search_var.get().lower().split() if w]
        games = [g for g in self.lib.games if self._passes(g, mode, folder, words)]
        if not games:
            messagebox.showinfo(APP_NAME, self.t("export_empty"))
            return
        last = str(self.settings.get("export_dir", "") or "")
        initial = last if last and Path(last).is_dir() else str(Path.home() / "Documents")
        path = filedialog.asksaveasfilename(parent=self.root, title=self.t("export_nocover"), initialdir=initial,
                                            initialfile=self.t("export_file"), defaultextension=".txt", filetypes=[("TXT", "*.txt")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8", newline="\r\n") as fh:
                fh.write("".join(g.stem + "\n" for g in games))
        except OSError as exc:
            messagebox.showerror(APP_NAME, str(exc))
            return
        self.settings.set("export_dir", str(Path(path).parent))
        msg = self.t("export_done", n=len(games), path=path)
        self.log(msg.replace("\n", " "), "ok")
        messagebox.showinfo(APP_NAME, msg)

    # ----- miniaturas --------------------------------------------------------

    def _image_thumb(self, path: Path):
        crop = eng.crop_for(self.lib, path)
        try:
            mtime = path.stat().st_mtime_ns
        except OSError:
            mtime = 0
        key = ("c", str(path), crop, mtime)

        def load() -> Image.Image:
            if path.suffix.lower() == ".cov":
                return ms_cov.decode_file(path).resize((self.tw, self.th), Image.Resampling.LANCZOS)
            with Image.open(path) as im:
                im.draft("RGB", (self.tw * 4, self.th * 4))
                im = im.convert("RGB")
                return crop_image(im, crop).resize((self.tw, self.th), Image.Resampling.LANCZOS)

        return key, load

    def _game_thumb(self, g: eng.Game):
        if g.cover is not None:
            return self._image_thumb(g.cover)
        if g.keeps_sd and g.sd_cov is not None:
            return self._image_thumb(g.sd_cov)
        return None, None

    def _thumb(self, key, loader, iid: str):
        self.key_items[key].add(iid)
        photo = self.thumbs.get(key)
        if photo is not None:
            return photo
        if key not in self.thumb_pending:
            self.thumb_pending.add(key)
            self.thumb_pool.submit(self._load_thumb, key, loader)
        return self.placeholder

    def _load_thumb(self, key, loader) -> None:
        try:
            img = loader()
        except Exception:
            img = None
        self.post(self._thumb_ready, key, img)

    def _thumb_ready(self, key, img: Image.Image | None) -> None:
        self.thumb_pending.discard(key)
        photo = ImageTk.PhotoImage(img) if img is not None else self.placeholder
        self.thumbs[key] = photo
        for iid in self.key_items.get(key, ()):
            if self.tree.exists(iid):
                self.tree.item(iid, image=photo)

    # ----- detalhes do jogo -------------------------------------------------

    def on_game_selected(self) -> None:
        sel = self.tree.selection()
        self.selected = self.iid_game.get(sel[0]) if sel else None
        self.update_details()

    def on_game_context(self, event) -> None:
        iid = self.tree.identify_row(event.y)
        if not iid:
            return
        self.tree.selection_set(iid)
        self.tree.focus(iid)
        self.on_game_selected()
        g = self.selected
        self.game_menu.entryconfigure(2, state="normal" if self._can_crop(g) else "disabled")
        self.game_menu.entryconfigure(4, state="normal" if g and g.source in ("manual", "none") else "disabled")
        self.game_menu.entryconfigure(6, state="normal" if self._can_write(g) else "disabled")
        self.game_menu.entryconfigure(7, state="normal" if g and g.short_name and not self.busy else "disabled")
        self.game_menu.tk_popup(event.x_root, event.y_root)

    def set_view(self, mode: str) -> None:
        self.view_mode = mode
        self.settings.set("view", mode)
        self._update_seg()
        self._request_preview()

    def _update_seg(self) -> None:
        for mode, b in self.seg_buttons.items():
            b.set_active(mode == self.view_mode)

    def _can_crop(self, g: eng.Game | None) -> bool:
        return g is not None and g.cover is not None and g.cover.suffix.lower() != ".cov" and not self.busy

    def _update_detail_buttons(self) -> None:
        g = self.selected
        self.b_choose.set_enabled(g is not None and not self.busy)
        self.b_online.set_enabled(g is not None and not self.busy and not self.online_loading)
        self.b_online_bulk.set_enabled(not self.busy and not self.online_loading and bool(self.lib.games))
        self.b_local_bulk.set_enabled(not self.busy and bool(self.lib.games))
        self.b_delete_all.set_enabled(not self.busy and any(f.covers for f in self.lib.folders.values()))
        self.b_crop.set_enabled(self._can_crop(g))
        self.b_show.set_enabled(g is not None and g.cover is not None)
        self.b_auto.set_enabled(g is not None and g.source in ("manual", "none") and not self.busy)
        self.b_none.set_enabled(g is not None and g.source != "none" and not self.busy)
        self.b_write.set_enabled(self._can_write(g))
        if g is not None and g.short_name:
            self.b_fix.grid()
            self.b_fix.set_enabled(not self.busy)
        else:
            self.b_fix.grid_remove()
        try:
            self.b_write_all.set_enabled(not self.busy and bool(self.lib.games) and self.rom_root() is not None)
        except AttributeError:
            pass

    def _can_write(self, g: eng.Game | None) -> bool:
        """Ha algo deste jogo para gravar ou apagar no cartao?"""
        if g is None or self.busy or self.rom_root() is None:
            return False
        if g.has_cover:
            return not g.on_sd or self.sd_same is False
        return g.on_sd and g.source == "none"

    def update_details(self) -> None:
        g = self.selected
        self._update_detail_buttons()
        if g is None:
            self.d_title.configure(text=self.t("no_selection"))
            for lbl in (self.d_path, self.d_cover, self.d_source, self.d_folder, self.d_sd, self.d_warn):
                lbl.configure(text="")
            self.canvas.show_text("")
            return
        self.d_title.configure(text=g.stem)
        self.d_path.configure(text=g.rel)
        if g.cover is not None:
            self.d_cover.configure(text=self.t("info_cover", name=g.cover.name), fg=Theme.Text)
        elif g.keeps_sd:
            self.d_cover.configure(text=self.t("info_cover_sd", name=g.sd_cov.name if g.sd_cov else ""), fg=Theme.Text)
        else:
            self.d_cover.configure(text=self.t("info_no_cover"), fg=Theme.Muted)
        source = ""
        if g.source == "auto":
            source = self.t("info_source_auto")
        elif g.source == "manual":
            source = self.t("info_source_manual")
        elif g.source == "none":
            source = self.t("info_source_none")
        elif g.keeps_sd:
            source = self.t("info_source_sd")
        if g.cover is not None and eng.crop_for(self.lib, g.cover) is not None:
            source += ("  " if source else "") + self.t("info_crop")
        self.d_source.configure(text=source)
        covers_after, entries_after = self.lib.folder_after(g.folder)
        over = covers_after > eng.MAX_COVERS_DIR or entries_after > eng.MAX_ENTRIES_DIR
        self.d_folder.configure(text=self.t("info_folder", folder=self.folder_name(g.folder), games=g.folder.games, covers=covers_after, limit=eng.MAX_COVERS_DIR),
                                fg=Theme.Error if over else Theme.Muted)
        self.d_warn.configure(text=self.t("info_short", name=g.rom.name, new=eng.fixed_rom_name(g.rom.name) or "?") if g.short_name else "")
        self._set_sd_status(None)
        self._request_preview()

    def _set_sd_status(self, same: bool | None) -> None:
        g = self.selected
        self.sd_same = same
        if g is None:
            return
        self.b_write.set_enabled(self._can_write(g))
        if g.has_cover and g.on_sd:
            if same is None:
                text, color = "…", Theme.Muted
            elif same:
                text, color = self.t("sd_same"), Theme.Success
            else:
                text, color = self.t("sd_diff"), Theme.AccentDark
        elif g.has_cover:
            text, color = self.t("sd_new", name=g.cov_name), Theme.AccentDark
        elif g.keeps_sd:
            text, color = self.t("sd_kept"), Theme.Success
        elif g.on_sd and g.source == "none":
            text, color = self.t("sd_remove"), Theme.Warning
        else:
            text, color = self.t("sd_none"), Theme.Muted
        self.d_sd.configure(text=text, fg=color)

    def _request_preview(self) -> None:
        if self.preview_after:
            self.root.after_cancel(self.preview_after)
        self.preview_after = self.root.after(90, self._start_preview)

    def _start_preview(self) -> None:
        self.preview_after = None
        g = self.selected
        self.preview_token += 1
        token = self.preview_token
        if g is None:
            self.canvas.show_text("")
            return
        mode = self.view_mode
        cover = g.cover
        crop = eng.crop_for(self.lib, cover) if cover else None
        keeps_sd = g.keeps_sd
        self.preview_image = None
        self.canvas.show_text(self.t("loading") if mode == "ed" and cover is not None else "")

        def console_cover() -> Image.Image | None:
            if cover is not None:
                return self.cache.preview(cover, crop)
            if keeps_sd:
                return eng.read_sd_cover(g)
            return None

        def work() -> None:
            img, same, nearest = None, None, True
            try:
                if mode == "ed":
                    entries = eng.folder_entries(g.rom.parent)
                    names = [name for name, _d in entries]
                    index = names.index(g.rom.name) if g.rom.name in names else 0
                    if g.short_name:  # e assim que a firmware mostra um nome curto
                        base, _, ext = g.rom.name.upper().partition(".")
                        entries = [(f"{base:<8}{ext:<3}", False) if n == g.rom.name else (n, d) for n, d in entries]
                    img = menu.render_menu(entries, index, None if g.short_name else console_cover())
                elif cover is not None:
                    img = open_cover_image(cover)
                    img.thumbnail((1024, 1024))
                    nearest = cover.suffix.lower() == ".cov"
                elif g.sd_cov is not None:
                    img = eng.read_sd_cover(g)
            except Exception as exc:  # noqa: BLE001
                self.post(self.log, f"{cover.name if cover else g.stem}: {exc}", "error")
            try:
                if cover is not None and g.sd_cov is not None:
                    same = g.sd_cov.read_bytes() == self.cache.cov(cover, crop)
            except Exception:
                same = None
            self.post(self._show_preview, token, img, same, nearest)

        self.pool.submit(work)

    def _show_preview(self, token: int, img: Image.Image | None, same: bool | None, nearest: bool) -> None:
        if token != self.preview_token:
            return
        self.preview_image = img
        self.preview_nearest = nearest
        self.canvas.show_image(img, nearest=nearest, empty_text=self.t("no_image"))
        self._set_sd_status(same)

    def open_zoom(self) -> None:
        g = self.selected
        if g is None or self.preview_image is None:
            return
        ZoomWindow(self, g.stem, self.preview_image, nearest=self.preview_nearest)

    # ----- acoes -------------------------------------------------------------

    def _guard(self) -> bool:
        if self.busy:
            messagebox.showinfo(APP_NAME, self.t("busy"))
            return False
        return True

    def _set_busy(self, busy: bool) -> None:
        self.busy = busy
        self._update_detail_buttons()
        self._fw_refresh()
        self.refresh_folders()

    def _after_assignment(self) -> None:
        eng.rematch(self.lib, self.variants_var.get())
        self.refresh_all()

    def action_choose(self) -> None:
        g = self.selected
        if g is None or not self._guard():
            return

        def picked(path: Path) -> None:
            library = self.cover_dir()
            if path.parent.resolve() != library.resolve():
                try:
                    online.check_cover_file(path)
                    path = online.move_to_covers(path, library, copy=True)
                except Exception as exc:  # noqa: BLE001
                    messagebox.showerror(APP_NAME, self.t("bad_cover", name=path.name, error=exc))
                    return
                self.lib.images = eng.scan_images(library)
            eng.set_manual(self.lib, g, path, self.map_path())
            self.log(f"{g.stem}  ←  {path.name}", "ok")
            self._after_assignment()

        CoverPicker(self, g, picked)

    def action_crop(self) -> None:
        g = self.selected
        if not self._can_crop(g) or not self._guard():
            return
        cover = g.cover  # type: ignore[union-attr]

        def saved(crop: eng.Crop | None) -> None:
            eng.save_crop(self.crop_path(), cover, crop)
            self.lib.crops = eng.read_crops(self.crop_path())
            self.log(self.t("crop_saved" if crop else "crop_removed", name=cover.name), "ok")
            self.refresh_all()

        CropDialog(self, cover, eng.crop_for(self.lib, cover), saved)

    def action_auto(self) -> None:
        g = self.selected
        if g is None or not self._guard():
            return
        eng.clear_manual(self.lib, g, self.map_path())
        self._after_assignment()

    def action_none(self) -> None:
        g = self.selected
        if g is None or not self._guard():
            return
        eng.set_manual(self.lib, g, None, self.map_path())
        self.log(f"{g.stem}  ←  {self.t('src_none')}")
        self._after_assignment()

    # ----- nomes curtos -------------------------------------------------------

    def action_fix_name(self) -> None:
        g = self.selected
        if g is None or not g.short_name or not self._guard():
            return
        new = eng.fixed_rom_name(g.rom.name)
        if new is None:
            messagebox.showwarning(APP_NAME, self.t("fix_impossible", name=g.rom.name))
            return
        if not messagebox.askokcancel(APP_NAME, self.t("fix_confirm", name=g.rom.name, new=new)):
            return
        self._rename([g])

    def action_fix_all(self) -> None:
        if not self._guard():
            return
        games = [g for g in self.lib.games if g.short_name and eng.fixed_rom_name(g.rom.name)]
        if not games:
            return
        lines = [f"{g.rel}  →  {eng.fixed_rom_name(g.rom.name)}" for g in games[:12]]
        if len(games) > 12:
            lines.append(self.t("more", n=len(games) - 12))
        if not messagebox.askokcancel(APP_NAME, self.t("fix_all_confirm", n=len(games), list="\n".join(lines))):
            return
        self._rename(games)

    def _rename(self, games: list[eng.Game]) -> None:
        manual = dict(self.lib.manual)
        self.log("—" * 40)
        for g in games:
            try:
                dest = eng.fix_short_name(g)
            except Exception as exc:  # noqa: BLE001
                self.log(f"{g.rel}: {exc}", "error")
                continue
            old_key = g.rel.upper()
            new_rel = (f"{g.folder.rel}/{dest.name}" if g.folder.rel else dest.name)
            if old_key in manual:  # a escolha manual acompanha o novo nome
                self.lib.manual[new_rel.upper()] = self.lib.manual.pop(old_key)
            self.log(self.t("fix_done", name=g.rom.name, new=dest.name), "ok")
            g.rom, g.rel = dest, new_rel
        eng.write_manual_map(self.map_path(), self.lib.manual)
        self.rescan()

    # ----- capas online -------------------------------------------------------

    def _online_error_text(self, exc: Exception | None) -> str:
        if isinstance(exc, online.OnlineError):
            return self.t(exc.code, detail=exc.detail)
        return str(exc)

    def with_online(self, then: Callable[[list], None]) -> None:
        """Busca a lista de capas online (uma vez por sessao) e chama `then` na thread da janela."""
        if self.online is not None:
            then(self.online)
            return
        if self.online_loading:
            return
        self.online_loading = True
        self._update_detail_buttons()
        self.show_banner(self.t("online_loading"), None)

        def work() -> None:
            try:
                covers, source = online.fetch_catalog(eng.app_data_dir())
                self.post(done, covers, source, None)
            except Exception as exc:  # noqa: BLE001
                self.post(done, None, "", exc)

        def done(covers, source: str, error: Exception | None) -> None:
            self.online_loading = False
            self.hide_banner()
            self._update_detail_buttons()
            if covers is None:
                text = self._online_error_text(error)
                self.log(text, "error")
                messagebox.showerror(APP_NAME, text)
                return
            self.online, self.online_source = covers, source
            self.log(self.t("online_list", n=len(covers), source=self.t("online_src_" + source)))
            then(covers)

        threading.Thread(target=work, daemon=True).start()

    def action_online(self) -> None:
        g = self.selected
        if g is None or not self._guard():
            return
        self.with_online(lambda covers: self.selected is g and not self.busy and OnlineCoverPicker(self, g, covers, self.online_source, lambda c: self._apply_online(g, c)))

    def _apply_online(self, g: eng.Game, cover: online.OnlineCover) -> None:
        folder = self.cover_dir()
        self._set_busy(True)
        self.show_banner(self.t("online_downloading_one", name=cover.name), 0)

        def progress(done: int, total: int) -> None:
            self.post(self.show_banner, self.t("online_downloading_one", name=cover.name), round(done * 100 / total) if total else None)

        def work() -> None:
            try:
                cached = online.download(cover, eng.app_data_dir(), progress)
                dest = online.move_to_covers(cached, folder, copy=True)
                self.post(self._covers_done, [(g, cover)], {cover.name: dest}, [], True)
            except Exception as exc:  # noqa: BLE001
                self.post(self._covers_done, [(g, cover)], {}, [(cover.name, self._online_error_text(exc))], True)

        threading.Thread(target=work, daemon=True).start()

    def _bulk_targets(self) -> list[eng.Game]:
        """Jogos sem capa nenhuma (nem escolhida aqui, nem no cartao), fora os marcados 'sem capa'."""
        return [g for g in self.lib.games if not g.will_have_cover and g.source != "none"]

    def action_online_bulk(self) -> None:
        if not self._guard() or not self.lib.games:
            return
        self.with_online(self._online_bulk_ready)

    def _online_bulk_ready(self, covers: list) -> None:
        if self.busy:
            return
        variants = self.variants_var.get()
        without = self._bulk_targets()
        pairs = [(g, c) for g in without if (c := online.best_match(g.stem, covers, variants)) is not None]
        if not pairs:
            messagebox.showinfo(APP_NAME, self.t("online_bulk_none", n=len(without)))
            return
        unique = {c.url: c for _g, c in pairs}
        mb = sum(c.size for c in unique.values()) / 1e6
        lines = [f"{g.stem}  ←  {c.name}" for g, c in pairs[:10]]
        if len(pairs) > 10:
            lines.append(self.t("more", n=len(pairs) - 10))
        if not messagebox.askokcancel(APP_NAME, self.t("online_bulk_confirm", n=len(pairs), without=len(without), mb=f"{mb:.1f}", list="\n".join(lines))):
            return
        folder = self.cover_dir()
        self._set_busy(True)
        todo = list(unique.values())
        self.show_banner(self.t("online_downloading", done=0, total=len(todo)), 0)
        self.log("—" * 40)

        def work() -> None:
            dests: dict[str, Path] = {}
            errors: list[tuple[str, str]] = []
            for i, c in enumerate(todo, start=1):
                try:
                    dests[c.name] = online.move_to_covers(online.download(c, eng.app_data_dir()), folder, copy=True)
                except Exception as exc:  # noqa: BLE001
                    errors.append((c.name, self._online_error_text(exc)))
                    if isinstance(exc, online.OnlineError) and exc.code == "online_rate":
                        break
                self.post(self.show_banner, self.t("online_downloading", done=i, total=len(todo)), round(i * 100 / len(todo)))
            self.post(self._covers_done, pairs, dests, errors, False)

        threading.Thread(target=work, daemon=True).start()

    # ----- capas locais --------------------------------------------------------

    def action_local_bulk(self) -> None:
        """Procura numa pasta do computador as capas dos jogos sem capa e copia para a ferramenta."""
        if not self._guard() or not self.lib.games:
            return
        last = str(self.settings.get("local_dir", "") or "")
        initial = last if last and Path(last).is_dir() else str(Path.home())
        chosen = filedialog.askdirectory(parent=self.root, title=self.t("local_choose"), initialdir=initial, mustexist=True)
        if not chosen:
            return
        folder = Path(chosen)
        self.settings.set("local_dir", str(folder))
        self._set_busy(True)
        self.show_banner(self.t("local_scanning", n=0), None)

        def work() -> None:
            try:
                found = online.scan_local(folder, progress=lambda n: self.post(self.show_banner, self.t("local_scanning", n=n), None))
                self.post(self._local_ready, folder, found, None)
            except Exception as exc:  # noqa: BLE001
                self.post(self._local_ready, folder, {}, exc)

        threading.Thread(target=work, daemon=True).start()

    def _local_ready(self, folder: Path, found: dict, error: Exception | None) -> None:
        self._set_busy(False)
        self.hide_banner()
        if error is not None:
            self.log(str(error), "error")
            messagebox.showerror(APP_NAME, str(error))
            return
        if not found:
            messagebox.showinfo(APP_NAME, self.t("local_no_images", folder=folder))
            return
        covers = [online.OnlineCover(name, 0, "local") for name in sorted(found, key=str.casefold)]
        variants = self.variants_var.get()
        without = self._bulk_targets()
        pairs = [(g, c) for g in without if (c := online.best_match(g.stem, covers, variants)) is not None]
        if not pairs:
            messagebox.showinfo(APP_NAME, self.t("local_none", images=len(found), folder=folder, n=len(without)))
            return
        lines = [f"{g.stem}  ←  {c.name}" for g, c in pairs[:10]]
        if len(pairs) > 10:
            lines.append(self.t("more", n=len(pairs) - 10))
        if not messagebox.askokcancel(APP_NAME, self.t("local_confirm", n=len(pairs), without=len(without), folder=folder, list="\n".join(lines))):
            return
        library = self.cover_dir()
        todo = sorted({c.name for _g, c in pairs})
        self._set_busy(True)
        self.show_banner(self.t("local_copying", done=0, total=len(todo)), 0)
        self.log("—" * 40)

        def work() -> None:
            dests: dict[str, Path] = {}
            errors: list[tuple[str, str]] = []
            for i, name in enumerate(todo, start=1):
                try:
                    online.check_cover_file(found[name])
                    dests[name] = online.move_to_covers(found[name], library, copy=True)
                except Exception as exc:  # noqa: BLE001
                    errors.append((name, str(exc)))
                self.post(self.show_banner, self.t("local_copying", done=i, total=len(todo)), round(i * 100 / len(todo)))
            self.post(self._covers_done, pairs, dests, errors, False, True)

        threading.Thread(target=work, daemon=True).start()

    def _covers_done(self, pairs: list, dests: dict, errors: list, single: bool, local: bool = False) -> None:
        self._set_busy(False)
        self.hide_banner()
        for name, text in errors:
            self.log(f"{name}: {text}", "error")
        lib = self.lib
        if dests:
            lib.images = eng.scan_images(lib.cover_dir)
            eng.rematch(lib, self.variants_var.get())
            by_rel = {g.rel: g for g in lib.games}
            for g, c in pairs:
                dest = dests.get(c.name)
                game = by_rel.get(g.rel)
                if dest is None or game is None:
                    continue
                # A escolha feita aqui fica gravada, mesmo que o nome nao case sozinho.
                if single or game.cover != dest:
                    eng.set_manual(lib, game, dest, self.map_path())
                self.log(self.t("local_saved" if local else "online_saved", game=game.stem, name=dest.name), "ok")
            eng.rematch(lib, self.variants_var.get())
            self.refresh_all()
        if single:
            if errors:
                messagebox.showerror(APP_NAME, errors[0][1])
            return
        done = sum(1 for _g, c in pairs if c.name in dests)
        msg = self.t("local_done" if local else "online_bulk_done", n=done)
        if errors:
            msg += "\n\n" + self.t("online_bulk_errors", n=len(errors))
        self.log(msg.replace("\n\n", " "), "ok" if not errors else "warn")
        messagebox.showinfo(APP_NAME, msg)

    # ----- gravacao ----------------------------------------------------------------

    def action_write(self) -> None:
        """Grava (ou apaga) so a capa do jogo selecionado."""
        g = self.selected
        if g is None or not self._guard() or not self._can_write(g):
            return
        self._run_write([g], single=g)  # confirma depois de checar os limites da pasta

    def action_write_all(self) -> None:
        if not self._guard():
            return
        if self.rom_root() is None or not self.lib.games:
            messagebox.showwarning(APP_NAME, self.t("games_empty"))
            return
        self._run_write(list(self.lib.games), single=None)

    def _run_write(self, games: list[eng.Game], single: eng.Game | None) -> None:
        self._set_busy(True)
        self.show_banner(self.t("checking", done=0, total=len(games)), 0)
        lib, cache = self.lib, self.cache

        def progress(done: int, total: int) -> None:
            self.post(self.show_banner, self.t("checking", done=done, total=max(1, total)), round(done * 100 / max(1, total)))

        def work() -> None:
            try:
                changes, failures, warnings = eng.prepare_write(lib, games, cache, progress)
                self.post(self._write_prepared, changes, failures, warnings, single, None)
            except Exception as exc:  # noqa: BLE001
                traceback.print_exc()
                self.post(self._write_prepared, [], [], [], single, exc)

        self.log("—" * 40)
        threading.Thread(target=work, daemon=True).start()

    def _write_prepared(self, changes: list, failures: list, warnings: list, single: eng.Game | None, error: Exception | None) -> None:
        self.hide_banner()
        for f in failures:
            self.log(f"{f['image']}: {f['error']}", "error")
        if error is not None:
            self._set_busy(False)
            self.log(str(error), "error")
            messagebox.showerror(APP_NAME, self.t("write_error", error=error))
            return
        to_sort = eng.folders_to_sort(self.lib) if single is None and self.sort_enabled() else []
        if not changes:
            self._set_busy(False)
            self.log(self.t("write_nothing"), "ok")
            if to_sort:
                if messagebox.askokcancel(APP_NAME, self.t("write_nothing") + "\n\n" + self.t("sort_only_confirm", n=len(to_sort))):
                    self._run_sort(lambda text: messagebox.showinfo(APP_NAME, text))
            elif single is None:
                messagebox.showinfo(APP_NAME, self.t("write_nothing"))
            return
        add = sum(1 for c in changes if c.action == "add")
        rep = sum(1 for c in changes if c.action == "replace")
        rem = sum(1 for c in changes if c.action == "remove")
        # Pasta que passaria do limite do EverDrive: nao grava nada, o usuario arruma a pasta antes.
        # So apagar capas nunca e bloqueado, porque isso ajuda a voltar para dentro do limite.
        warn_lines = []
        for w in warnings:
            if all(c.action == "remove" for c in changes if c.game.folder is w.folder):
                continue
            name = self.folder_name(w.folder)
            if w.covers > eng.MAX_COVERS_DIR:
                warn_lines.append(self.t("warn_covers", folder=name, n=w.covers, limit=eng.MAX_COVERS_DIR, over=w.covers - eng.MAX_COVERS_DIR))
            if w.entries > eng.MAX_ENTRIES_DIR:
                warn_lines.append(self.t("warn_entries", folder=name, n=w.entries, limit=eng.MAX_ENTRIES_DIR, over=w.entries - eng.MAX_ENTRIES_DIR))
        if warn_lines:
            self._set_busy(False)
            msg = (self.t("warn_title") + "\n\n" + "\n\n".join(warn_lines)
                   + "\n\n" + self.t("warn_fix", limit=eng.MAX_COVERS_DIR, rec=eng.RECOMMENDED_GAMES)
                   + "\n\n" + self.t("warn_blocked"))
            self.log(self.t("warn_title"), "error")
            for line in warn_lines:
                self.log(line.lstrip("• "), "error")
            self.log(self.t("warn_blocked"), "error")
            messagebox.showerror(APP_NAME, msg)
            return
        short = sum(1 for c in changes if c.game.short_name and c.action != "remove")
        if single is not None:
            key = "write_confirm" if single.has_cover else "write_confirm_remove"
            if not messagebox.askokcancel(APP_NAME, self.t(key, name=single.stem, file=single.target.name, folder=self.folder_name(single.folder))):
                self._set_busy(False)
                return
        else:
            msg = self.t("write_confirm_all", dir=self.rom_root(), add=add, rep=rep, rem=rem, folders=len({id(c.game.folder) for c in changes}))
            if short:
                msg += "\n\n" + self.t("warn_short", n=short)
            if failures:
                msg += "\n\n" + self.t("write_failures", n=len(failures))
            if to_sort:
                msg += "\n\n" + self.t("sort_line", n=len(to_sort))
            if not messagebox.askokcancel(APP_NAME, msg, icon="warning" if (rem or rep) else "question"):
                self._set_busy(False)
                return
        backup = self.backup_var.get()
        report_root = self.report_root()
        self.show_banner(self.t("writing", done=0, total=len(changes)), 0)
        lib = self.lib

        def progress(done: int, total: int) -> None:
            self.post(self.show_banner, self.t("writing", done=done, total=max(1, total)), round(done * 100 / max(1, total)))

        def work() -> None:
            try:
                report = eng.apply_write(lib, changes, report_root, backup, progress, lambda t: self.post(self.log, t))
                self.post(self._write_done, report, single, None)
            except Exception as exc:  # noqa: BLE001
                traceback.print_exc()
                self.post(self._write_done, None, single, exc)

        threading.Thread(target=work, daemon=True).start()

    def _write_done(self, report: dict | None, single: eng.Game | None, error: Exception | None) -> None:
        self._set_busy(False)
        self.hide_banner()
        self.refresh_all()
        if error is not None or report is None:
            self.log(str(error), "error")
            messagebox.showerror(APP_NAME, self.t("write_error", error=error))
            return
        msg = self.t("write_done", add=report["added"], rep=report["replaced"], rem=report["removed"])
        if report["failures"]:
            msg += "\n\n" + self.t("write_failures", n=len(report["failures"]))
        self.log(msg.replace("\n\n", " "), "ok" if not report["failures"] else "warn")
        if report.get("backup_dir"):
            self.log(self.t("backup_log", path=report["backup_dir"]))
        if single is None and self.sort_enabled() and eng.folders_to_sort(self.lib):
            self._run_sort(lambda text: messagebox.showinfo(APP_NAME, msg + "\n\n" + text))
        elif single is None or report["failures"]:
            messagebox.showinfo(APP_NAME, msg)

    # ----- ordem alfabetica no cartao -------------------------------------------

    def _run_sort(self, then: Callable[[str], None], lib: eng.Library | None = None) -> None:
        """Ordena as pastas fora de ordem em segundo plano; `then` recebe o texto do resultado."""
        self._set_busy(True)
        self.show_banner(self.t("sort_progress", done=0, total=1), 0)
        lib = lib or self.lib

        def progress(done: int, total: int) -> None:
            self.post(self.show_banner, self.t("sort_progress", done=done, total=max(1, total)), round(done * 100 / max(1, total)))

        def work() -> None:
            try:
                self.post(done, eng.sort_card(lib, progress, lambda t: self.post(self.log, t)), None)
            except Exception as exc:  # noqa: BLE001
                traceback.print_exc()
                self.post(done, None, exc)

        def done(report: dict | None, error: Exception | None) -> None:
            self._set_busy(False)
            self.hide_banner()
            if report is None:
                text = self.t("sort_failed", error=error)
            else:
                text = self.t("sort_done", n=len(report["sorted"]))
                if report["still"]:
                    text += " " + self.t("sort_still", n=len(report["still"]))
                if report["errors"]:
                    text = self.t("sort_failed", error=report["errors"][0])
            self.log(text, "ok" if report and not report["still"] and not report["errors"] else "warn")
            self.rescan()
            then(text)

        threading.Thread(target=work, daemon=True).start()

    def action_delete_all(self) -> None:
        """Apaga todos os .cov do cartao: o EverDrive fica sem nenhuma capa."""
        if not self._guard():
            return
        paths = eng.all_sd_covers(self.lib)
        if not paths:
            messagebox.showinfo(APP_NAME, self.t("delete_none"))
            return
        backup = self.backup_var.get()
        msg = self.t("delete_confirm", n=len(paths), dir=self.rom_root()) + self.t("delete_backup" if backup else "delete_no_undo")
        if not messagebox.askyesno(APP_NAME, msg, icon="warning", default="no"):
            return
        self._delete(paths, backup, "delete")

    def action_delete_orphans(self) -> None:
        if not self._guard():
            return
        paths = self.lib.orphans()
        if not paths:
            return
        lines = [str(p.relative_to(self.lib.root)) if self.lib.root else p.name for p in paths[:12]]
        if len(paths) > 12:
            lines.append(self.t("more", n=len(paths) - 12))
        backup = self.backup_var.get()
        msg = self.t("orphans_confirm", n=len(paths), list="\n".join(lines)) + self.t("delete_backup" if backup else "delete_no_undo")
        if not messagebox.askyesno(APP_NAME, msg, icon="warning", default="no"):
            return
        self._delete(paths, backup, "orphans")

    # ----- organizar jogos em subpastas ------------------------------------------

    def action_organize(self) -> None:
        if not self._guard() or self.rom_root() is None:
            return
        folders = [f for f in self.lib.folders.values() if f.games]
        if not folders:
            return
        start = max(folders, key=lambda f: f.games)
        sel = self.ftree.selection() if self.ftree.winfo_exists() else ()
        picked = self.lib.folders.get(self.ftree_rel.get(sel[0])) if sel else None
        if picked is not None and picked.games:
            start = picked
        OrganizeDialog(self, folders, start, self._run_organize)

    def _run_organize(self, folder: eng.Folder, moves: list[eng.Move]) -> None:
        self._set_busy(True)
        self.log("—" * 40)
        self.log(self.t("organize_start", folder=self.folder_name(folder)))
        lib, report_root, map_path = self.lib, self.report_root(), self.map_path()

        def progress(done: int, total: int) -> None:
            self.post(self.show_banner, self.t("organize_moving", done=done, total=max(1, total)), round(done * 100 / max(1, total)))

        def work() -> None:
            try:
                report = eng.apply_organize(lib, folder, moves, report_root, map_path, progress, lambda t: self.post(self.log, t))
                self.post(done, report, None)
            except Exception as exc:  # noqa: BLE001
                traceback.print_exc()
                self.post(done, None, exc)

        def done(report: dict | None, error: Exception | None) -> None:
            self._set_busy(False)
            self.hide_banner()
            if report is None:
                self.log(str(error), "error")
                messagebox.showerror(APP_NAME, self.t("write_error", error=error))
                self.rescan()
                return
            groups = len({Path(m["to"]).parent.name for m in report["moved"]})
            msg = self.t("organize_done", n=len(report["moved"]), groups=groups)
            if report["failures"]:
                for f in report["failures"]:
                    self.log(f"{f['rom']}: {self.t('organize_err_' + f['error']) if f['error'] in ('rom', 'cov') else f['error']}", "error")
                msg += "\n\n" + self.t("organize_failed", n=len(report["failures"]))
            self.log(msg.replace("\n\n", " "), "ok" if not report["failures"] else "warn")
            self.log(self.t("organize_report", path=report["run_dir"]))
            if self.sort_enabled():
                # As pastas novas ja nascem em ordem; a pasta de cima pode ter ficado fora de ordem.
                games, folders = eng.scan_card(self.lib.root)
                fresh = eng.Library(root=self.lib.root, games=games, folders=folders)
                if eng.folders_to_sort(fresh):
                    self._run_sort(lambda text: messagebox.showinfo(APP_NAME, msg + "\n\n" + text), fresh)
                    return
            self.rescan()
            messagebox.showinfo(APP_NAME, msg)

        self.show_banner(self.t("organize_moving", done=0, total=len(moves)), 0)
        threading.Thread(target=work, daemon=True).start()

    def _delete(self, paths: list[Path], backup: bool, tag: str) -> None:
        result = eng.delete_covers(self.lib, paths, self.report_root(), backup, tag)
        self.log("—" * 40)
        for err in result["errors"]:
            self.log(err, "error")
        self.log(self.t("delete_done", n=len(result["deleted"])), "ok")
        if result["backup_dir"]:
            self.log(self.t("backup_log", path=result["backup_dir"]))
        self.rescan()


# ---------------------------------------------------------------------------
# Dialogos


class Dialog(tk.Toplevel):
    def __init__(self, app: App, title: str, size: tuple[int, int]) -> None:
        super().__init__(app.root)
        self.app = app
        self.title(title)
        self.configure(bg=Theme.PageBack)
        self.transient(app.root)
        w = min(app.s(size[0]), self.winfo_screenwidth() - 40)
        h = min(app.s(size[1]), self.winfo_screenheight() - 90)
        x = max(0, app.root.winfo_rootx() + (app.root.winfo_width() - w) // 2)
        y = max(0, app.root.winfo_rooty() + (app.root.winfo_height() - h) // 2)
        self.geometry(f"{w}x{h}+{x}+{y}")
        self.minsize(app.s(size[0] * 0.8), app.s(size[1] * 0.8))
        try:
            self.iconbitmap(str(resource_path("app.ico")))
        except tk.TclError:
            pass
        self.bind("<Escape>", lambda _e: self.destroy())
        self.after(10, self._take_focus)

    def _take_focus(self) -> None:
        try:
            self.grab_set()
            self.focus_force()
        except tk.TclError:
            pass


class OrganizeDialog(Dialog):
    """Escolhe a pasta e o jeito de separar os jogos em subpastas por letra, com previa."""

    def __init__(self, app: App, folders: list[eng.Folder], start: eng.Folder, on_ok: Callable[[eng.Folder, list[eng.Move]], None]) -> None:
        super().__init__(app, app.t("organize_title"), (680, 600))
        self.folders = sorted(folders, key=lambda f: f.rel.casefold())
        self.on_ok = on_ok
        self.moves: list[eng.Move] = []
        s = app.s

        tk.Label(self, text=app.t("organize_hint"), bg=Theme.PageBack, fg=Theme.Muted, anchor="w", justify="left",
                 wraplength=s(630)).pack(fill="x", padx=s(18), pady=(s(14), s(8)))
        row = tk.Frame(self, bg=Theme.PageBack)
        row.pack(fill="x", padx=s(18))
        tk.Label(row, text=app.t("organize_folder"), bg=Theme.PageBack, fg=Theme.Text).pack(side="left")
        self.combo = ttk.Combobox(row, state="readonly", width=40,
                                  values=[f"{app.folder_name(f)}  ({app.t('organize_n_games', n=f.games)})" for f in self.folders])
        self.combo.pack(side="left", padx=(s(8), 0))
        self.combo.current(self.folders.index(start))
        self.combo.bind("<<ComboboxSelected>>", lambda _e: self.refresh())

        self.mode = tk.StringVar(value=app.settings.get("organize_mode", "letter"))
        if self.mode.get() not in eng.ORGANIZE_MODES:
            self.mode.set("letter")
        modes = tk.Frame(self, bg=Theme.PageBack)
        modes.pack(fill="x", padx=s(18), pady=(s(10), 0))
        for m in eng.ORGANIZE_MODES:
            ttk.Radiobutton(modes, text=app.t("organize_mode_" + m), value=m, variable=self.mode, command=self.refresh).pack(anchor="w", pady=(0, s(2)))

        frame = tk.Frame(self, bg=Theme.Border)
        frame.pack(fill="both", expand=True, padx=s(18), pady=(s(10), 0))
        inner = tk.Frame(frame, bg=Theme.Card)
        inner.pack(fill="both", expand=True, padx=1, pady=1)
        self.tree = ttk.Treeview(inner, columns=("games", "state"), show="tree headings", selectmode="none", style="Plain.Treeview")
        self.tree.heading("#0", text=app.t("organize_col_folder"), anchor="w")
        self.tree.heading("games", text=app.t("col_games"), anchor="w")
        self.tree.heading("state", text=app.t("col_state"), anchor="w")
        self.tree.column("#0", width=s(110), stretch=False)
        self.tree.column("games", width=s(60), stretch=False)
        self.tree.column("state", width=s(440), stretch=True)
        self.tree.tag_configure("error", foreground=Theme.Error)
        self.tree.tag_configure("warn", foreground=Theme.Warning)
        sb = ttk.Scrollbar(inner, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True)

        self.info = tk.Label(self, text="", bg=Theme.PageBack, fg=Theme.Text, anchor="w", justify="left", wraplength=s(630))
        self.info.pack(fill="x", padx=s(18), pady=(s(8), 0))
        buttons = tk.Frame(self, bg=Theme.PageBack)
        buttons.pack(fill="x", padx=s(18), pady=s(12))
        self.b_ok = FlatButton(buttons, app.t("organize_go"), self.ok, kind="accent", font=app.f_bold)
        self.b_ok.pack(side="right")
        FlatButton(buttons, app.t("cancel"), self.destroy).pack(side="right", padx=(0, s(8)))
        self.refresh()

    @property
    def folder(self) -> eng.Folder:
        return self.folders[max(0, self.combo.current())]

    def refresh(self) -> None:
        app, folder = self.app, self.folder
        self.moves = eng.plan_organize(app.lib, folder, self.mode.get())
        self.tree.delete(*self.tree.get_children())
        groups: dict[str, list[eng.Move]] = {}
        for m in self.moves:
            groups.setdefault(m.group, []).append(m)
        for group in sorted(groups):
            ms = groups[group]
            dest = folder.path / group
            existing = app.lib.folders.get(f"{folder.rel}/{group}" if folder.rel else group)
            total = len(ms) + (existing.games if existing else 0)
            notes, tag = [app.t("organize_exists") if dest.is_dir() else app.t("organize_new")], ()
            bad = sum(1 for m in ms if m.error)
            if bad:
                notes.append(app.t("organize_skip", n=bad))
                tag = ("error",)
            if total > eng.MAX_COVERS_DIR:
                notes.append(app.t("organize_still_big", limit=eng.MAX_COVERS_DIR))
                tag = ("error",)
            elif total > eng.RECOMMENDED_GAMES and not tag:
                notes.append(app.t("st_slow", rec=eng.RECOMMENDED_GAMES))
                tag = ("warn",)
            self.tree.insert("", "end", text="  " + group, values=(total, "  ".join(notes)), tags=tag)
        ok = sum(1 for m in self.moves if not m.error)
        self.info.configure(text=app.t("organize_info", n=ok, groups=len({m.group for m in self.moves if not m.error}), folder=app.folder_name(folder)))
        self.b_ok.set_enabled(ok > 0)

    def ok(self) -> None:
        app, folder = self.app, self.folder
        moves = [m for m in self.moves if not m.error]
        if not moves:
            return
        groups = sorted({m.group for m in moves})
        if not messagebox.askyesno(APP_NAME, app.t("organize_confirm", n=len(moves), folder=app.folder_name(folder), path=folder.path,
                                                   groups=", ".join(groups)), icon="warning", default="no", parent=self):
            return
        app.settings.set("organize_mode", self.mode.get())
        self.destroy()
        self.on_ok(folder, self.moves)


class ZoomWindow(Dialog):
    """Previa ampliada, com opcao de salvar como PNG."""

    def __init__(self, app: App, name: str, img: Image.Image, nearest: bool) -> None:
        super().__init__(app, app.t("zoom_title", name=name), (1000, 760))
        self.img, self.nearest, self.name = img, nearest, name
        bar = tk.Frame(self, bg=Theme.PageBack)
        bar.pack(side="bottom", fill="x", padx=app.s(14), pady=app.s(12))
        FlatButton(bar, app.t("save_png"), self.save, kind="accent", font=app.f_bold).pack(side="right")
        tk.Label(bar, text=f"{img.width}x{img.height}", bg=Theme.PageBack, fg=Theme.Muted, font=app.f_small).pack(side="left")
        canvas = PreviewCanvas(self, app.s(640), app.s(480))
        canvas.pack(fill="both", expand=True, padx=app.s(14), pady=(app.s(14), 0))
        canvas.show_image(img, nearest=nearest)

    def save(self) -> None:
        safe = "".join(c if c.isalnum() or c in " -_()." else "_" for c in self.name).strip() or "preview"
        path = filedialog.asksaveasfilename(parent=self, defaultextension=".png", initialfile=safe + ".png", filetypes=[("PNG", "*.png")])
        if not path:
            return
        out = self.img
        if self.nearest:
            out = out.resize((out.width * 3, out.height * 3), Image.Resampling.NEAREST)
        try:
            out.save(path)
        except OSError as exc:
            messagebox.showerror(APP_NAME, str(exc), parent=self)
            return
        self.app.log(self.app.t("saved_png", path=path), "ok")


class CoverPicker(Dialog):
    def __init__(self, app: App, game: eng.Game, on_pick: Callable[[Path], None]) -> None:
        super().__init__(app, app.t("picker_title", game=game.stem), (900, 640))
        self.game = game
        self.on_pick = on_pick
        self.current: Path | None = None
        self.iids: dict[str, Path] = {}
        self.suggested = eng.suggest_covers(app.lib, game)
        s = app.s

        tk.Label(self, text=app.t("picker_hint"), bg=Theme.PageBack, fg=Theme.Muted, anchor="w").pack(fill="x", padx=s(18), pady=(s(14), s(6)))
        bar = tk.Frame(self, bg=Theme.PageBack)
        bar.pack(fill="x", padx=s(18))
        tk.Label(bar, text=app.t("search"), bg=Theme.PageBack, fg=Theme.Muted).pack(side="left")
        self.search = tk.StringVar()
        entry = ttk.Entry(bar, textvariable=self.search, width=40)
        entry.pack(side="left", padx=(s(6), 0))
        entry.focus_set()
        self.search.trace_add("write", lambda *_: self.refresh())

        body = tk.Frame(self, bg=Theme.PageBack)
        body.pack(fill="both", expand=True, padx=s(18), pady=s(10))
        body.grid_rowconfigure(0, weight=1)
        body.grid_columnconfigure(0, weight=1)
        frame = tk.Frame(body, bg=Theme.Border)
        frame.grid(row=0, column=0, sticky="nsew")
        inner = tk.Frame(frame, bg=Theme.Card)
        inner.pack(fill="both", expand=True, padx=1, pady=1)
        self.tree = ttk.Treeview(inner, show="tree", selectmode="browse")
        sb = ttk.Scrollbar(inner, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True)
        self.tree.tag_configure("suggest", foreground=Theme.AccentDark)
        self.tree.bind("<<TreeviewSelect>>", lambda _e: self.on_select())
        self.tree.bind("<Double-1>", lambda e: self.tree.identify_row(e.y) and self.use())

        side = tk.Frame(body, bg=Theme.PageBack)
        side.grid(row=0, column=1, sticky="ns", padx=(s(14), 0))
        self.canvas = PreviewCanvas(side, app.cw, app.ch)
        self.canvas.pack()
        tk.Label(side, text=app.t("view_ms"), bg=Theme.PageBack, fg=Theme.Muted, font=app.f_small).pack(pady=(s(4), 0))
        self.name = tk.Label(side, text="", bg=Theme.PageBack, fg=Theme.Text, wraplength=app.cw, justify="left")
        self.name.pack(fill="x", pady=(s(6), 0))

        buttons = tk.Frame(self, bg=Theme.PageBack)
        buttons.pack(fill="x", padx=s(18), pady=(0, s(16)))
        self.b_use = FlatButton(buttons, app.t("use_cover"), self.use, kind="accent", font=app.f_bold)
        self.b_use.pack(side="right")
        FlatButton(buttons, app.t("cancel"), self.destroy).pack(side="right", padx=(0, s(8)))
        FlatButton(buttons, app.t("browse_file"), self.browse).pack(side="left")
        self.refresh()

    def refresh(self) -> None:
        app = self.app
        self.tree.delete(*self.tree.get_children())
        self.iids.clear()
        words = [w for w in self.search.get().lower().split() if w]
        if words:
            items = [p for p in app.lib.images if all(w in p.name.lower() for w in words)]
            suggested = set()
        else:
            suggested = set(self.suggested)
            items = self.suggested + [p for p in app.lib.images if p not in suggested]
        first = None
        for i, path in enumerate(items[:3000]):
            iid = f"p{i}"
            self.iids[iid] = path
            key, loader = app._image_thumb(path)
            photo = app.thumbs.get(key)
            if photo is None:
                photo = app.placeholder
                self._load(key, loader, iid)
            self.tree.insert("", "end", iid=iid, text="  " + path.name, image=photo, tags=("suggest",) if path in suggested else ())
            if first is None or path == self.game.cover:
                first = iid
        if first:
            self.tree.selection_set(first)
            self.tree.see(first)
        else:
            self.on_select()

    def _load(self, key, loader, iid: str) -> None:
        def work() -> None:
            try:
                img = loader()
            except Exception:
                img = None
            self.app.post(done, img)

        def done(img) -> None:
            if img is not None and key not in self.app.thumbs:
                self.app.thumbs[key] = ImageTk.PhotoImage(img)
            photo = self.app.thumbs.get(key)
            try:
                if photo is not None and self.winfo_exists() and self.tree.exists(iid) and self.iids.get(iid):
                    self.tree.item(iid, image=photo)
            except tk.TclError:
                pass

        self.app.thumb_pool.submit(work)

    def on_select(self) -> None:
        sel = self.tree.selection()
        self.current = self.iids.get(sel[0]) if sel else None
        self.b_use.set_enabled(self.current is not None)
        self.name.configure(text=self.current.name if self.current else "")
        self.show(self.current)

    def show(self, path: Path | None) -> None:
        app = self.app
        if path is None:
            self.canvas.show_text("")
            return
        self.canvas.show_text(app.t("loading"))
        crop = eng.crop_for(app.lib, path)

        def work() -> None:
            try:
                img = app.cache.preview(path, crop)
            except Exception:
                img = None
            app.post(self._shown, path, img)

        app.pool.submit(work)

    def _shown(self, path: Path, img) -> None:
        try:
            if not self.winfo_exists() or path != self.current:
                return
        except tk.TclError:
            return
        self.canvas.show_image(img, nearest=True, empty_text=self.app.t("no_image"))

    def browse(self) -> None:
        initial = self.app.settings.get("browse_dir") or str(Path.home())
        selected = filedialog.askopenfilename(parent=self, initialdir=initial, filetypes=[(self.app.t("covers_filter"), "*.png *.jpg *.jpeg *.bmp *.gif *.webp *.cov"), ("*", "*.*")])
        if selected:
            self.app.settings.set("browse_dir", str(Path(selected).parent))
            self.current = Path(selected)
            self.use()

    def use(self) -> None:
        if self.current is None:
            return
        path = self.current
        self.destroy()
        self.on_pick(path)


class OnlineCoverPicker(Dialog):
    """Lista as capas online, com busca e previa ja convertida."""

    def __init__(self, app: App, game: eng.Game, covers: list, source: str, on_pick: Callable[[online.OnlineCover], None]) -> None:
        super().__init__(app, app.t("online_title", game=game.stem), (900, 640))
        self.game, self.covers, self.on_pick = game, covers, on_pick
        self.best = online.best_match(game.stem, covers, True)
        self.current: online.OnlineCover | None = self.best
        self.iids: dict[str, online.OnlineCover] = {}
        self.token = 0
        self.after_id: str | None = None
        s = app.s

        hint = app.t("online_hint", n=len(covers), source=app.t("online_src_" + source)) + " " + app.t("online_found" if self.best else "online_not_exact")
        tk.Label(self, text=hint, bg=Theme.PageBack, fg=Theme.Muted, anchor="w", justify="left", wraplength=s(840)).pack(fill="x", padx=s(18), pady=(s(14), s(6)))
        bar = tk.Frame(self, bg=Theme.PageBack)
        bar.pack(fill="x", padx=s(18))
        tk.Label(bar, text=app.t("search"), bg=Theme.PageBack, fg=Theme.Muted).pack(side="left")
        self.search = tk.StringVar()
        entry = ttk.Entry(bar, textvariable=self.search, width=40)
        entry.pack(side="left", padx=(s(6), 0))
        entry.focus_set()
        entry.bind("<Down>", lambda _e: self.tree.focus_set())
        self.search.trace_add("write", lambda *_: self.refresh())

        body = tk.Frame(self, bg=Theme.PageBack)
        body.pack(fill="both", expand=True, padx=s(18), pady=s(10))
        body.grid_rowconfigure(0, weight=1)
        body.grid_columnconfigure(0, weight=1)
        frame = tk.Frame(body, bg=Theme.Border)
        frame.grid(row=0, column=0, sticky="nsew")
        inner = tk.Frame(frame, bg=Theme.Card)
        inner.pack(fill="both", expand=True, padx=1, pady=1)
        self.tree = ttk.Treeview(inner, show="tree", selectmode="browse", style="Plain.Treeview")
        sb = ttk.Scrollbar(inner, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True)
        self.tree.tag_configure("suggest", foreground=Theme.AccentDark, font=app.f_bold)
        self.tree.bind("<<TreeviewSelect>>", lambda _e: self.on_select())
        self.tree.bind("<Double-1>", lambda e: self.tree.identify_row(e.y) and self.use())
        self.bind("<Return>", lambda _e: self.use())

        side = tk.Frame(body, bg=Theme.PageBack)
        side.grid(row=0, column=1, sticky="ns", padx=(s(14), 0))
        self.canvas = PreviewCanvas(side, app.cw, app.ch)
        self.canvas.pack()
        tk.Label(side, text=app.t("view_ms"), bg=Theme.PageBack, fg=Theme.Muted, font=app.f_small).pack(pady=(s(4), 0))
        self.name = tk.Label(side, text="", bg=Theme.PageBack, fg=Theme.Text, wraplength=app.cw, justify="left")
        self.name.pack(fill="x", pady=(s(6), 0))

        buttons = tk.Frame(self, bg=Theme.PageBack)
        buttons.pack(fill="x", padx=s(18), pady=(0, s(16)))
        self.b_use = FlatButton(buttons, app.t("online_use"), self.use, kind="accent", font=app.f_bold)
        self.b_use.pack(side="right")
        FlatButton(buttons, app.t("cancel"), self.destroy).pack(side="right", padx=(0, s(8)))
        FlatButton(buttons, app.t("online_open_page"), lambda: webbrowser.open(self.current.page if self.current and self.current.page else online.PAGE_URL)).pack(side="left")
        self.refresh()

    def refresh(self) -> None:
        self.tree.delete(*self.tree.get_children())
        self.iids.clear()
        query = self.search.get().strip()
        if query:
            items = [c for c in self.covers if online.matches_search(c, query)]
        else:
            items = ([self.best] if self.best else []) + [c for c in self.covers if c is not self.best]
        select = None
        for i, c in enumerate(items):
            iid = f"o{i}"
            self.iids[iid] = c
            suggest = not query and c is self.best
            label = "  " + c.title + ("  [.cov]" if c.name.lower().endswith(".cov") else "") + (self.app.t("online_suggest") if suggest else "")
            self.tree.insert("", "end", iid=iid, text=label, tags=("suggest",) if suggest else ())
            if c is self.current:
                select = iid
        if select is None and query and items:
            select = "o0"
        if select:
            self.tree.selection_set(select)
            self.tree.see(select)
        else:
            self.current = None
            self.on_select()

    def on_select(self) -> None:
        sel = self.tree.selection()
        c = self.iids.get(sel[0]) if sel else None
        if c is not None:
            self.current = c
        self.b_use.set_enabled(c is not None)
        where = self.app.t("online_src_" + c.source) + (f" · {c.folder}" if c.folder else "") if c else ""
        self.name.configure(text=f"{c.name}\n{where}" if c else "")
        if self.after_id:
            self.after_cancel(self.after_id)
        self.token += 1
        if c is None:
            self.canvas.show_text("")
            return
        self.canvas.show_text(self.app.t("online_preview_loading"))
        self.after_id = self.after(350, lambda t=self.token, cover=c: self._preview(t, cover))

    def _preview(self, token: int, cover: online.OnlineCover) -> None:
        self.after_id = None
        app = self.app

        def work() -> None:
            img, error = None, None
            try:
                path = online.download(cover, eng.app_data_dir(), stop=lambda: token != self.token)
                img = app.cache.preview(path, None)
            except InterruptedError:
                return
            except Exception as exc:  # noqa: BLE001
                error = app._online_error_text(exc)
            app.post(self._shown, token, img, error)

        app.pool.submit(work)

    def _shown(self, token: int, img, error: str | None) -> None:
        try:
            if not self.winfo_exists() or token != self.token:
                return
        except tk.TclError:
            return
        if error:
            self.canvas.show_text(error)
        else:
            self.canvas.show_image(img, nearest=True, empty_text=self.app.t("no_image"))

    def use(self) -> None:
        sel = self.tree.selection()
        cover = self.iids.get(sel[0]) if sel else None
        if cover is None:
            return
        self.destroy()
        self.on_pick(cover)


class CropDialog(Dialog):
    def __init__(self, app: App, cover: Path, crop: eng.Crop | None, on_save: Callable[[eng.Crop | None], None]) -> None:
        super().__init__(app, app.t("crop_title", name=cover.name), (980, 660))
        self.cover = cover
        self.on_save = on_save
        with Image.open(cover) as im:
            self.source = im.convert("RGB")
        self.is_auto = crop is None
        self.crop: eng.Crop = crop or ms_cov.auto_crop(self.source.width, self.source.height)
        self.scale_view = 1.0
        self.offset = (0, 0)
        self.drag = (0.0, 0.0)
        self.dragging = False
        self.photo = None
        self.preview_after = None
        self.preview_token = 0
        s = app.s

        tk.Label(self, text=app.t("crop_hint"), bg=Theme.PageBack, fg=Theme.Muted, anchor="w").pack(fill="x", padx=s(18), pady=(s(14), s(8)))
        body = tk.Frame(self, bg=Theme.PageBack)
        body.pack(fill="both", expand=True, padx=s(18))
        self.canvas = tk.Canvas(body, bg="#202226", highlightthickness=0)
        self.canvas.pack(side="left", fill="both", expand=True)
        side = tk.Frame(body, bg=Theme.PageBack)
        side.pack(side="left", fill="y", padx=(s(14), 0))
        self.ms = PreviewCanvas(side, app.cw, app.ch)
        self.ms.pack()
        tk.Label(side, text=app.t("crop_preview"), bg=Theme.PageBack, fg=Theme.Muted, font=app.f_small).pack(pady=(s(4), 0))

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<MouseWheel>", lambda e: self.zoom(0.92 if e.delta > 0 else 1.08))
        self.canvas.bind("<Configure>", lambda _e: self.redraw())

        buttons = tk.Frame(self, bg=Theme.PageBack)
        buttons.pack(fill="x", padx=s(18), pady=s(14))
        FlatButton(buttons, app.t("zoom_in"), lambda: self.zoom(0.88)).pack(side="left")
        FlatButton(buttons, app.t("zoom_out"), lambda: self.zoom(1.14)).pack(side="left", padx=(s(6), 0))
        FlatButton(buttons, app.t("crop_reset"), self.reset).pack(side="left", padx=(s(6), 0))
        FlatButton(buttons, app.t("crop_save"), self.save, kind="accent", font=app.f_bold).pack(side="right")
        FlatButton(buttons, app.t("cancel"), self.destroy).pack(side="right", padx=(0, s(8)))
        self.schedule_preview()

    def redraw(self) -> None:
        self.canvas.delete("all")
        w, h = max(1, self.canvas.winfo_width()), max(1, self.canvas.winfo_height())
        scale = min(w / self.source.width, h / self.source.height)
        dw, dh = max(1, round(self.source.width * scale)), max(1, round(self.source.height * scale))
        self.scale_view = scale
        self.offset = ((w - dw) // 2, (h - dh) // 2)
        self.photo = ImageTk.PhotoImage(self.source.resize((dw, dh), Image.Resampling.BILINEAR))
        self.canvas.create_image(self.offset[0], self.offset[1], anchor="nw", image=self.photo)
        l, t, r, b = self.box()
        ox, oy = self.offset
        for rect in ((ox, oy, ox + dw, t), (ox, b, ox + dw, oy + dh), (ox, t, l, b), (r, t, ox + dw, b)):
            self.canvas.create_rectangle(*rect, fill="#000000", stipple="gray50", width=0)
        self.canvas.create_rectangle(l, t, r, b, outline="#ffd400", width=3)

    def box(self) -> tuple[float, float, float, float]:
        ox, oy = self.offset
        l, t, r, b = self.crop
        sw, sh = self.source.width * self.scale_view, self.source.height * self.scale_view
        return ox + l * sw, oy + t * sh, ox + r * sw, oy + b * sh

    def to_norm(self, x: float, y: float) -> tuple[float, float]:
        ox, oy = self.offset
        nx = (x - ox) / (self.source.width * self.scale_view)
        ny = (y - oy) / (self.source.height * self.scale_view)
        return max(0.0, min(1.0, nx)), max(0.0, min(1.0, ny))

    def on_press(self, e) -> None:
        l, t, r, b = self.box()
        cx, cy = self.to_norm(e.x, e.y)
        bl, bt, br, bb = self.crop
        if l <= e.x <= r and t <= e.y <= b:
            self.drag = ((bl + br) / 2 - cx, (bt + bb) / 2 - cy)
        else:
            self.drag = (0.0, 0.0)
            self.set_center(cx, cy)
        self.dragging = True

    def on_drag(self, e) -> None:
        if self.dragging:
            cx, cy = self.to_norm(e.x, e.y)
            self.set_center(cx + self.drag[0], cy + self.drag[1])

    def on_release(self, _e) -> None:
        self.dragging = False
        self.schedule_preview()

    def set_center(self, cx: float, cy: float) -> None:
        l, t, r, b = self.crop
        w, h = r - l, b - t
        cx = max(w / 2, min(1 - w / 2, cx))
        cy = max(h / 2, min(1 - h / 2, cy))
        self.crop = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        self.is_auto = False
        self.redraw()

    def zoom(self, factor: float) -> None:
        l, t, r, b = self.crop
        cx, cy = (l + r) / 2, (t + b) / 2
        w = min(1.0, max(0.08, (r - l) * factor))
        h = min(1.0, max(0.08, (b - t) * factor))
        if w >= 1.0 or h >= 1.0:
            self.reset()
            return
        self.crop = (0, 0, w, h)
        self.set_center(cx, cy)
        self.schedule_preview()

    def reset(self) -> None:
        self.crop = ms_cov.auto_crop(self.source.width, self.source.height)
        self.is_auto = True
        self.redraw()
        self.schedule_preview()

    def current_crop(self) -> eng.Crop | None:
        return None if self.is_auto else tuple(round(float(v), 6) for v in self.crop)  # type: ignore[return-value]

    def schedule_preview(self) -> None:
        if self.preview_after:
            self.after_cancel(self.preview_after)
        self.preview_after = self.after(250, self.start_preview)

    def start_preview(self) -> None:
        self.preview_after = None
        self.preview_token += 1
        token = self.preview_token
        crop = self.current_crop()
        app = self.app

        def work() -> None:
            try:
                img = app.cache.preview(self.cover, crop)
            except Exception:
                img = None
            app.post(self.show_preview, token, img)

        app.pool.submit(work)

    def show_preview(self, token: int, img) -> None:
        try:
            if token != self.preview_token or not self.winfo_exists() or img is None:
                return
        except tk.TclError:
            return
        self.ms.show_image(img, nearest=True)

    def save(self) -> None:
        crop = self.current_crop()
        self.destroy()
        self.on_save(crop)


# ---------------------------------------------------------------------------


def main() -> int:
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("TavinhoGames.EDMSCoverTools")
    except Exception:
        pass
    root = tk.Tk()
    try:
        root.iconbitmap(default=str(resource_path("app.ico")))
    except tk.TclError:
        pass
    scale = max(1.0, root.winfo_fpixels("1i") / 96.0)
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    w, h = min(int(1320 * scale), sw - 40), min(int(860 * scale), sh - 90)
    root.geometry(f"{w}x{h}+{max(0, (sw - w) // 2)}+{max(0, (sh - h) // 2 - 20)}")
    root.minsize(min(int(1000 * scale), w), min(int(620 * scale), h))
    app = App(root)
    if app.settings.get("zoomed", True):
        try:
            root.state("zoomed")
        except tk.TclError:
            pass

    def on_close() -> None:
        try:
            app.settings.set("zoomed", root.state() == "zoomed")
        finally:
            root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_close)
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
