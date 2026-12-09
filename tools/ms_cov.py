"""Formato .cov da firmware de capas do EverDrive Master System.

Arquivo: "COV1", largura e altura em tiles (14x18), 10 bytes reservados, os
tiles no formato do VDP do Master System (4 bits por pixel, planos por linha)
e 16 bytes de paleta (CRAM: --BBGGRR). A capa fica na tela em 112x144 pixels.

A conversao e a mesma do conversor original (Source/png_to_cov.py): mesmo
corte centralizado, mesmo redimensionamento, mesmos ajustes de contraste,
nitidez e brilho, mesma paleta. Sem recorte manual, o .cov gerado aqui e
identico byte a byte ao do conversor original.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

MAGIC = b"COV1"
W_TILES = 14
H_TILES = 18
TILE = 8
WIDTH = W_TILES * TILE  # 112
HEIGHT = H_TILES * TILE  # 144
HEADER_SIZE = 16
PAL_SIZE = 16
TILE_BYTES = W_TILES * H_TILES * 32
FILE_SIZE = HEADER_SIZE + TILE_BYTES + PAL_SIZE  # 8096

# Ajustes do conversor original (modo padrao, sem dither).
CONTRAST = 1.35
SHARPNESS = 2.0
BRIGHTNESS = 1.0

RESERVED_PALETTE = [(0, 0, 0, 0), (1, 255, 255, 255)]  # 0 = preto, 1 = branco do texto do menu
FALLBACK = [0x15, 0x2A, 0x0A, 0x30, 0x03, 0x0F, 0x33, 0x3C, 0x12, 0x24, 0x09, 0x06, 0x18, 0x21]

Crop = tuple[float, float, float, float]  # esquerda, topo, direita, base (0..1)


def sms_level(value: float) -> int:
    return max(0, min(3, int(round(value / 85))))


def rgb_to_cram(rgb) -> int:
    r, g, b = rgb[:3]
    return sms_level(r) | (sms_level(g) << 2) | (sms_level(b) << 4)


def cram_to_rgb(cram: int) -> tuple[int, int, int]:
    return ((cram & 0x03) * 85, ((cram >> 2) & 0x03) * 85, ((cram >> 4) & 0x03) * 85)


def _build_palette(image: Image.Image) -> list[tuple[int, int, int, int]]:
    quantized = image.quantize(colors=14, method=Image.Quantize.MEDIANCUT)
    raw = quantized.getpalette()[: 14 * 3]
    palette = RESERVED_PALETTE[:]
    used = {0x00, 0x3F}
    for i in range(0, len(raw), 3):
        cram = rgb_to_cram(raw[i : i + 3])
        if cram in used:
            continue
        used.add(cram)
        r, g, b = cram_to_rgb(cram)
        palette.append((len(palette), r, g, b))
        if len(palette) == 16:
            break
    for cram in FALLBACK:
        if len(palette) == 16:
            break
        if cram in used:
            continue
        used.add(cram)
        r, g, b = cram_to_rgb(cram)
        palette.append((len(palette), r, g, b))
    return palette


def _center_crop(image: Image.Image) -> Image.Image:
    """Corte centralizado do conversor original (mesmos arredondamentos)."""
    target = WIDTH / HEIGHT
    width, height = image.size
    ratio = width / height
    if ratio > target:
        new_width = int(height * target)
        left = (width - new_width) // 2
        image = image.crop((left, 0, left + new_width, height))
    elif ratio < target:
        new_height = int(width / target)
        top = (height - new_height) // 2
        image = image.crop((0, top, width, top + new_height))
    return image


def auto_crop(width: int, height: int) -> Crop:
    """O corte centralizado, em fracoes da imagem (para o editor de recorte)."""
    target = WIDTH / HEIGHT
    ratio = width / height
    if ratio > target:
        crop_w = int(height * target)
        left = (width - crop_w) // 2
        return (left / width, 0.0, (left + crop_w) / width, 1.0)
    crop_h = int(width / target)
    top = (height - crop_h) // 2
    return (0.0, top / height, 1.0, (top + crop_h) / height)


def prepare(image: Image.Image, crop: Crop | None = None) -> Image.Image:
    image = image.convert("RGB")
    if crop is None:
        image = _center_crop(image)
    else:
        l, t, r, b = crop
        w, h = image.size
        box = (round(l * w), round(t * h), round(r * w), round(b * h))
        if box[2] - box[0] < 1 or box[3] - box[1] < 1:
            image = _center_crop(image)
        else:
            image = image.crop(box)
    image = image.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    image = ImageOps.autocontrast(image, cutoff=1)
    image = ImageEnhance.Brightness(image).enhance(BRIGHTNESS)
    image = ImageEnhance.Contrast(image).enhance(CONTRAST)
    image = ImageEnhance.Sharpness(image).enhance(SHARPNESS)
    return image


def _nearest(pixel, palette) -> int:
    r, g, b = pixel[:3]
    best_index, best_dist = 0, 1 << 30
    for index, pr, pg, pb in palette:
        dist = (r - pr) ** 2 + (g - pg) ** 2 + (b - pb) ** 2
        if dist < best_dist:
            best_dist, best_index = dist, index
    return best_index


def encode(image: Image.Image, crop: Crop | None = None) -> bytes:
    """Imagem (qualquer tamanho) -> bytes do .cov."""
    image = prepare(image, crop)
    palette = _build_palette(image)
    data = image.tobytes()
    memo: dict[bytes, int] = {}
    indices = bytearray(WIDTH * HEIGHT)
    for i in range(WIDTH * HEIGHT):
        px = data[i * 3 : i * 3 + 3]
        idx = memo.get(px)
        if idx is None:
            idx = memo[px] = _nearest(px, palette)
        indices[i] = idx

    out = bytearray(MAGIC)
    out += bytes((W_TILES, H_TILES))
    out += bytes(10)
    for ty in range(H_TILES):
        for tx in range(W_TILES):
            for row in range(TILE):
                planes = [0, 0, 0, 0]
                base = (ty * TILE + row) * WIDTH + tx * TILE
                for col in range(TILE):
                    color = indices[base + col]
                    bit = 1 << (7 - col)
                    if color & 1:
                        planes[0] |= bit
                    if color & 2:
                        planes[1] |= bit
                    if color & 4:
                        planes[2] |= bit
                    if color & 8:
                        planes[3] |= bit
                out += bytes(planes)
    cram = [0] * 16
    for index, r, g, b in palette:
        cram[index] = rgb_to_cram((r, g, b))
    out += bytes(cram)
    return bytes(out)


def encode_file(path: Path, crop: Crop | None = None) -> bytes:
    with Image.open(path) as im:
        return encode(im, crop)


def is_cov(data: bytes) -> bool:
    """Do jeito que a firmware confere: assinatura e tamanho em tiles."""
    return len(data) >= HEADER_SIZE and data[:4] == MAGIC and 0 < data[4] <= W_TILES and 0 < data[5] <= H_TILES and len(data) >= HEADER_SIZE + data[4] * data[5] * 32


def decode(data: bytes) -> Image.Image:
    """Bytes do .cov -> imagem RGB, como o console mostra."""
    if not is_cov(data):
        raise ValueError("not a COV1 file")
    w, h = data[4], data[5]
    tile_bytes = w * h * 32
    pal_off = HEADER_SIZE + tile_bytes
    if len(data) >= pal_off + PAL_SIZE:
        rgb = [cram_to_rgb(c) for c in data[pal_off : pal_off + PAL_SIZE]]
    else:
        # Sem paleta no arquivo a firmware usa a paleta do menu.
        rgb = [cram_to_rgb(c) for c in (0x00, 0x3F, 0, 0, 0, 0, 0, 0, 0, 0x15, 0, 0x0A, 0, 0, 0, 0)]
    pw, ph = w * TILE, h * TILE
    pixels = bytearray(pw * ph)
    pos = HEADER_SIZE
    for ty in range(h):
        for tx in range(w):
            for row in range(TILE):
                p0, p1, p2, p3 = data[pos : pos + 4]
                pos += 4
                base = (ty * TILE + row) * pw + tx * TILE
                for col in range(TILE):
                    bit = 7 - col
                    pixels[base + col] = ((p0 >> bit) & 1) | (((p1 >> bit) & 1) << 1) | (((p2 >> bit) & 1) << 2) | (((p3 >> bit) & 1) << 3)
    img = Image.frombytes("P", (pw, ph), bytes(pixels))
    flat: list[int] = []
    for c in rgb:
        flat.extend(c)
    img.putpalette(flat)
    return img.convert("RGB")


def decode_file(path: Path) -> Image.Image:
    return decode(path.read_bytes())


__all__ = ["FILE_SIZE", "HEIGHT", "WIDTH", "Crop", "auto_crop", "decode", "decode_file", "encode", "encode_file", "is_cov"]
