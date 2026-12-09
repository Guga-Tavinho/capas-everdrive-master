"""Simulacao da tela do file browser do EverDrive Master System com a firmware
de capas: lista de 18 jogos a esquerda, capa de 112x144 a direita.

Posicoes tiradas de Source/sys_sms.c (guiDrawBrowser e guiDrawCover). As cores
do texto sao aproximadas.
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

SCREEN_W, SCREEN_H = 256, 192
ROWS = 18  # SYS_BR_ROWS no Master System
LIST_X, LIST_Y = 1, 1
COVER_X, COVER_Y = 18, 3  # em tiles
NAME_LEN = COVER_X - LIST_X - 1  # 16 caracteres por linha
FULL_NAME_Y = LIST_Y + ROWS + 3

BACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREY = (170, 170, 170)
YELLOW = (255, 255, 85)


def _font() -> bytes:
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    try:
        return (base / "font_sms.bin").read_bytes()
    except OSError:
        return bytes(1024)


_FONT = _font()


def _char(img: Image.Image, ch: str, tx: int, ty: int, color: tuple[int, int, int]) -> None:
    code = ord(ch) if ord(ch) < 160 else ord("?")
    idx = code - 32
    if idx < 0 or idx * 8 + 8 > len(_FONT):
        return
    px = img.load()
    for row in range(8):
        bits = _FONT[idx * 8 + row]
        for col in range(8):
            if bits & (0x80 >> col):
                px[tx * 8 + col, ty * 8 + row] = color


def _text(img: Image.Image, text: str, tx: int, ty: int, color, max_len: int = 32) -> None:
    for i, ch in enumerate(text[:max_len]):
        if tx + i >= SCREEN_W // 8:
            break
        _char(img, ch, tx + i, ty, color)


def render_menu(entries: list[tuple[str, bool]], index: int, cover: Image.Image | None) -> Image.Image:
    """entries: (nome, e_pasta) na ordem do diretorio; index: item selecionado."""
    img = Image.new("RGB", (SCREEN_W, SCREEN_H), BACK)
    total = len(entries)
    pages = max(1, (total + ROWS - 1) // ROWS)
    page = (index // ROWS) * ROWS if total else 0
    _text(img, f"Pagina {page // ROWS + 1} de {pages}", LIST_X, LIST_Y, WHITE)
    _text(img, "Instagram: @tavinho.games", 1, LIST_Y + 1, WHITE)
    y = LIST_Y + 2
    if total == 0:
        _text(img, "There are no files", 7, 11, WHITE)
    for i in range(page, min(page + ROWS, total)):
        name, is_dir = entries[i]
        if i == index:
            _text(img, ">", LIST_X, y, WHITE)
            _text(img, name, LIST_X + 2, y, YELLOW if is_dir else WHITE, NAME_LEN - 2)
            _text(img, name, LIST_X, FULL_NAME_Y, YELLOW if is_dir else WHITE, NAME_LEN)
            if len(name) > NAME_LEN:
                _text(img, name[NAME_LEN:], LIST_X, FULL_NAME_Y + 1, YELLOW if is_dir else WHITE, NAME_LEN)
        else:
            _text(img, name, LIST_X, y, YELLOW if is_dir else GREY, NAME_LEN)
        y += 1
    if cover is not None:
        img.paste(cover.convert("RGB").crop((0, 0, min(cover.width, 112), min(cover.height, 144))), (COVER_X * 8, COVER_Y * 8))
    return img


__all__ = ["render_menu"]
