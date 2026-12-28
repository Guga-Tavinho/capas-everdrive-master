"""Pause pelo controle (cima+1+2, ou 5 segundos para voltar ao menu): o mesmo patch que a
firmware aplica ao gravar o jogo.

  python pause_patch.py PASTA_OU_ROM ...          mostra quais jogos sao compativeis
  python pause_patch.py --gravar DESTINO ROM ...  grava copias alteradas em DESTINO

As ROMs originais nunca sao alteradas. Manter igual a _bi_pause_sector em Source/bios_msed.s.
"""
import argparse
import sys
from pathlib import Path

HOOK = bytes.fromhex("f5dbdce631200adbdc2fe63120f9cd6600")
# para jogo que ignora o botao de pause: silencia e para tudo ate apertar de novo
GELA = bytes.fromhex("f5dbdce631201cdbdc2fe63120f93e9fd37fc62030fadbdce63120fadbdc2fe63120f9")
# com volta ao menu: so chama menu_rom, que a firmware poe no ultimo banco da flash. por
# isso so serve no EverDrive, nunca em --gravar
NOVO = bytes.fromhex("f5dbdce631200c3afefff53e3f32feffcd0340")
TAM_MENU = 0xF0000  # a firmware reserva os ultimos 64 KB da flash
EXTENSOES = {".sms", ".sg", ".sc"}
TAM_LEITURA = 0x8000 + 512  # tudo o que a firmware olha: 32 KB e o cabecalho do dump
TAM_MAX = 0x100000  # a firmware nao abre roms maiores

MOTIVOS = {
    "pequeno": "arquivo pequeno demais",
    "grande": "maior que 1 MB, o EverDrive nao abre",
    "sem_rotina": "sem rotina de pause em 0x66",
    "interrupcao": "interrupcao em 0x38 de tipo nao suportado",
    "confere": "o jogo confere a propria ROM e nao abre se ela mudar",
    "sem_espaco": "sem espaco livre seguro nos primeiros 32 KB",
    "ja_tem": "ja tem o pause pelo controle",
}


# avisos somados a posicao na LISTA:
CURTO = 0x8000  # hook sem o jp final, que nunca roda se a interrupcao comeca com jp. so pausa
CONGELA = 0xC000  # congela, porque a pausa do proprio jogo so acaba com o botao do console

# Jogos sem espaco pela regra geral, com um lugar conferido um a um: texto do autor,
# lixo de fabrica ou enchimento que o jogo nunca le nem executa.
# (assinatura do 1o setor, byte em 0x39): posicao. Manter igual a pause_lista em bios_msed.s.
LISTA = {
    (0xddc8, 0x1e): 0x0040,  # alien 3
    (0x524f, 0x53): 0x0044,  # andre agassi tennis
    (0x2a5e, 0xf5): 0x5f20,  # argos no juujiken
    (0x4733, 0xf0): 0x8051,  # ariel - the little mermaid
    (0x0aac, 0xdb): 0x1d08,  # astro warrior
    (0x7aeb, 0x53): 0x804e,  # basket ball nightmare
    (0xf745, 0xf5): 0x0000,  # castle, the: limpa a ram ate 0xffff, o que tira o hook do lugar
    (0x1781, 0x2a): 0x0018,  # champions of europe
    (0x4196, 0x5a): 0xc03b,  # championship golf
    (0xcfeb, 0xd7): 0x0040,  # cheese cat-astrophe starring speedy gonzales
    (0x20a4, 0xe5): 0xc0e0,  # chuck rock
    (0x0cd7, 0x35): 0xc03b,  # chuck rock 2
    (0xfff4, 0xe0): 0x0044,  # dinobasher starring bignose the caveman
    (0x6c08, 0xdc): 0x0040,  # doki doki penguin land - uchuu daibouken
    (0xc648, 0xdc): 0x0040,  # dragon - the bruce lee story
    (0xbfc2, 0xa8): 0x03d0,  # f1
    (0xdf2a, 0x3c): 0x6a20,  # gauntlet
    (0x232d, 0xdb): 0x1d10,  # hang-on & astro warrior
    (0x9aba, 0xdb): 0x7f80,  # hang-on
    (0xde93, 0xb1): 0x0040,  # home alone
    (0x5f0f, 0x3a): 0x0078,  # incredible hulk, the
    (0xd39b, 0xdb): 0x001a,  # indiana jones and the last crusade
    (0xe08a, 0xdb): 0x00e8,  # james pond 2 - codename robocod
    (0xbbba, 0xf0): 0x8022,  # jurassic park
    (0xf5f9, 0xd1): 0x00b0,  # krusty's fun house
    (0x370f, 0xd2): 0x7a20,  # kung fu kid
    (0x51a0, 0x46): 0x7a20,  # makai retsuden
    (0xae27, 0xdb): 0xc0e0,  # marble madness
    (0x663e, 0xfe): 0x003f,  # monaco gp
    (0x865f, 0x43): 0x0078,  # mortal kombat
    (0x3f13, 0x15): 0x0080,  # mortal kombat 2
    (0xba0c, 0xdb): 0x6420,  # outrun 3d
    (0x4880, 0xdc): 0x0040,  # penguin land
    (0x00bb, 0xe5): 0x001f,  # populous
    (0xe9fd, 0x18): 0x0040,  # running battle
    (0x221e, 0xf5): 0x5f20,  # rygar
    (0xbf11, 0xdb): 0x1d08,  # sapo xule - s.o.s lagoa poluida
    (0xf514, 0x73): 0x0040,  # sonic the hedgehog
    (0xccdf, 0xdb): 0x00a0,  # super kick off
    (0x0b20, 0xf5): 0x6020,  # super tetris
    (0x654d, 0xe5): 0x00e0,  # superman - the man of steel
    (0x04cb, 0xf5): 0x0137,  # the smurfs
    (0xc771, 0xe1): 0xc3c0,  # trivial pursuit
    (0x7a62, 0xe5): 0x00e0,  # wwf wrestlemania - steel cage challenge
    (0x5225, 0xf5): 0x0090,  # world cup usa 94
    (0xb903, 0x05): 0x5c20,  # xenon 2
    (0x9f68, 0xc3): 0x7dd0,  # zillion
    (0xf76f, 0xc3): 0x7dd0,  # zillion
    (0x9b62, 0xb5): 0xf020,  # bank panic (sg-1000)
}

# Quantos bytes a mais, depois do hook, tambem sao texto ou enchimento, para os cheats. So para os
# lugares da LISTA no 1o setor: nos outros livre() confere.
SOBRA = {
    (0xf514, 0x73): 12,  # sonic the hedgehog
    (0x3f13, 0x15): 29,  # mortal kombat 2
    (0x865f, 0x43): 5,  # mortal kombat
    (0x5f0f, 0x3a): 22,  # incredible hulk, the
    (0xf5f9, 0xd1): 9,  # krusty's fun house
    (0x4880, 0xdc): 12,  # penguin land
    (0x6c08, 0xdc): 12,  # doki doki penguin land - uchuu daibouken
}

# Jogos em que a pausa so acaba com o botao do console: com NOVO, congela em vez de chamar a
# rotina deles. Mesma chave da LISTA. Manter igual a pause_congela em bios_msed.s.
TRAVAM = {
    (0x0bc3, 0xe5),  # arcade smash hits
    (0xb695, 0xf1),  # chuck rock ii - son of chuck
    (0xc648, 0xdc),  # dragon - the bruce lee story
    (0x4877, 0xf5),  # ecco the dolphin
    (0x1e20, 0xdb),  # hustle chummy
    (0x4ede, 0x9b),  # joe montana football
    (0x562c, 0xac),  # king's quest - quest for the crown
    (0x498b, 0x88),  # out run europa
    (0x934b, 0xe5),  # super space invaders
    (0x4293, 0xdb),  # taz-mania
    (0x9909, 0xdb),  # taz-mania (europe)
    (0xe531, 0xdb),  # yamato
}


# instrucoes que funcionam em qualquer endereco, por tamanho
OPS = {**dict.fromkeys(b"\xc5\xd5\xe5\xf5\x08\xd9\xf3", 1), **dict.fromkeys(b"\xdb\x3e", 2),
       **dict.fromkeys(b"\xc3\xcd\x3a\x2a\x21\x32", 3)}


def inicio_interrupcao(s):
    """Primeiras instrucoes em 0x38, ate liberar os 3 bytes do jp, e a volta para o resto."""
    p = 0x38
    if s[p] == 0xF3:  # di, ja esta desligada aqui
        p += 1
    antes = b"\xf1"  # pop af
    if s[p] == 0xF5:  # push af: ja feito no hook, poupa 21 ciclos (out run)
        antes = b""
        p += 1
    elif s[p] == 0x18:  # jr no inicio vira jp
        if p == 0x38 and s[0x3A] not in (0x00, 0xFF):
            return None  # o jr so tem 2 bytes e o de 0x3a e codigo de outra rotina
        return antes + bytes((0xC3, (p + 2 + s[p + 1]) & 0xFF, 0))
    copia = p
    while p < 0x3B:
        n = 4 if s[p:p + 2] == b"\xed\x73" else OPS.get(s[p])
        if n is None:
            return None
        p += n
    return antes + s[copia:p] + bytes((0xC3, p, 0))


def livre(s, fim, tam):
    """Cabe o hook terminando em fim? Exige 2 bytes a mais antes dele."""
    trecho = s[fim + 1 - tam - 2:fim + 1]
    return trecho in (bytes(tam + 2), b"\xff" * (tam + 2))


def troca_slot1(s):
    """Procura ld (0xfffe),a / ld (0xfffe),hl, setor por setor como a firmware.

    ld a,1 antes nao conta: e o banco que ja esta la."""
    for b in range(0, 0x8000, 512):
        t = s[b:b + 512]
        if t[:2] == b"\xfe\xff" and b and s[b - 1] in (0x22, 0x32) or t[510:] in (b"\x22\xfe", b"\x32\xfe"):
            return True  # cortada entre dois setores
        i = t.find(b"\xfe\xff", 1)
        while i >= 0:
            if t[i - 1] in (0x22, 0x32) and (i < 3 or t[i - 3:i - 1] != b"\x3e\x01"):
                return True
            i = t.find(b"\xfe\xff", i + 1)
    return False


def escolher_hook(s):
    """0x66 so com retn: o jogo ignora o botao de pause, entao o hook congela."""
    return GELA if s[0x66] == 0xED else HOOK


def assinatura(s):
    h = 0
    for b in s[:512]:
        h = ((h << 1 & 0xFFFF | h >> 15) + b) & 0xFFFF
    return h, s[0x39]


def codemasters(s):
    """Mapper em que 0xfffe nao troca o banco: a regra de osSetRomCfg, sem conferir o tamanho."""
    return len(s) >= 0x8000 and 8 <= s[0x7FE0] <= 32 and s[0x7FE9] != 0 and s[0x7FEA:0x7FF0] == bytes(6)


def montar(s, extra=0):
    """Devolve (posicao, codigo do hook), ou None se nao ha lugar. A interrupcao ja foi aceita.

    extra = bytes de cheats, que ficam no hook antes do inicio da interrupcao."""
    pos, hook, _ = procurar(s, escolher_hook(s), extra)
    return (pos, hook) if hook else None


def montar_menu(s, tamanho, extra=0):
    """Igual a montar, com o hook que tambem volta ao menu. None = a firmware usa montar."""
    if tamanho > TAM_MENU or codemasters(s):
        return None
    pos, hook, tipo = procurar(s, NOVO, extra)
    if not hook:
        return None
    if troca_slot1(s):
        tipo -= 2
    hook = bytearray(hook)
    if pos < 0x4000:
        hook[17] = tipo
    elif tipo != 3:
        return None
    else:
        volta = pos + 16
        hook[13:19] = bytes((0xCD, volta & 0xFF, volta >> 8, 0x32, 0xFE, 0xFF))
    return pos, bytes(hook)


def menu_congela(s):
    """Jogos que menu_rom reconhece sozinha: impossible mission e pat riley basketball."""
    return s[0x72:0x74] == b"\x00\x2b" or s[0x6F:0x71] == b"\xa5\x1f"


def escolha_da_firmware(s, tamanho):
    """Para um jogo aceito por analisar: (volta ao menu, congela em vez de chamar o pause do jogo)."""
    com_menu = montar_menu(s, tamanho)
    hook = (com_menu or montar(s))[1]
    if hook.startswith(GELA):
        return False, True
    tipo = hook[17] if com_menu and com_menu[0] < 0x4000 else 3
    return bool(com_menu), bool(com_menu) and (s[0x66] == 0xED or not tipo & 1 or menu_congela(s))


def procurar(s, base, extra=0):
    """Devolve (posicao, hook com o inicio da interrupcao, entrada de menu_rom)."""
    nada = 0, None, 3
    inicio = bytes(extra) + inicio_interrupcao(s)
    hook = base + inicio
    tam = len(hook)
    geral = 3  # entrada de menu_rom pela regra geral
    pos = LISTA.get(assinatura(s))
    if base == NOVO and assinatura(s) in TRAVAM:
        geral = 2
    for fim in range(0xFF, tam + 4, -1):
        if livre(s, fim, tam):
            return fim + 1 - tam, hook, geral
    if pos == 0:  # nao mexer
        return nada
    if pos and not (base == NOVO and CURTO <= pos < CONGELA):
        tipo = geral
        if pos >= CONGELA:
            pos -= CONGELA
            if base == NOVO:
                tipo = 2
            else:
                hook = GELA + inicio
        elif pos >= CURTO:
            pos -= CURTO
            hook = hook[:-3]
        if pos < 0x200 and extra > SOBRA.get(assinatura(s), 0):
            return nada
        # no 1o setor a assinatura ja garante o conteudo
        return (pos, hook, tipo) if pos < 0x200 or livre(s, pos + len(hook) - 1, len(hook)) else nada
    if len(s) >= 0x4000 and livre(s, 0x3FFF, tam):
        return 0x4000 - tam, hook, geral
    if len(s) >= 0x8000 and not troca_slot1(s) and livre(s, 0x7FEF, tam):
        return 0x7FF0 - tam, hook, geral
    return nada


def analisar(inicio, tamanho):
    """inicio = primeiros TAM_LEITURA bytes do arquivo, tamanho = o do arquivo todo.

    Devolve (posicao do hook, None) ou (None, codigo em MOTIVOS)."""
    if tamanho > TAM_MAX:
        return None, "grande"
    base = cabecalho(tamanho)
    s = bytes(inicio[base:base + 0x8000])
    if len(s) < 512:
        return None, "pequeno"
    if s[0x66] in (0x00, 0xFF) and s[0x69] in (0x00, 0xFF):
        return None, "sem_rotina"
    if s[0x67:0x69] == b"\x0b\x04":  # california games 2
        return None, "confere"
    if s[0x38] == 0xC3:
        destino = s[0x39] | s[0x3A] << 8
        if s[destino:].startswith((HOOK, GELA, NOVO[:13])):
            return None, "ja_tem"
    if inicio_interrupcao(s) is None:
        return None, "interrupcao"
    lugar = montar(s) or montar_menu(s, tamanho - base)
    return (lugar[0], None) if lugar else (None, "sem_espaco")


def cabecalho(tamanho):
    """Dump com cabecalho de 512 bytes, como a firmware trata."""
    return 512 if (tamanho + 511) // 512 % 2 else 0


def analisar_arquivo(caminho):
    with open(caminho, "rb") as f:
        inicio = f.read(TAM_LEITURA)
        tamanho = f.seek(0, 2)
    return analisar(inicio, tamanho)


def aplicar(rom, menu=False):
    """Devolve (rom alterada, None) ou (None, codigo em MOTIVOS).

    menu = igual ao que a firmware grava, que so funciona no EverDrive."""
    _, motivo = analisar(rom[:TAM_LEITURA], len(rom))
    if motivo:
        return None, motivo
    base = cabecalho(len(rom))
    s = bytearray(rom[base:])
    inicio = bytes(s[:0x8000])
    lugar = menu and montar_menu(inicio, len(s)) or montar(inicio)
    if not lugar:
        return None, "sem_espaco"
    pos, hook = lugar
    s[pos:pos + len(hook)] = hook
    s[0x38:0x3B] = bytes((0xC3, pos & 0xFF, pos >> 8))
    return rom[:base] + bytes(s), None


def main():
    ap = argparse.ArgumentParser(description="Pause pelo controle (cima+1+2) em jogos de Master System")
    ap.add_argument("entradas", nargs="+", type=Path, help="ROMs ou pastas")
    ap.add_argument("--gravar", type=Path, metavar="DESTINO", help="pasta para as copias alteradas")
    a = ap.parse_args()

    roms = []
    for e in a.entradas:
        if e.is_dir():
            roms += sorted(p for p in e.rglob("*") if p.is_file() and p.suffix.lower() in EXTENSOES)
        elif e.is_file():
            roms.append(e)
        else:
            sys.exit(f"nao encontrado: {e}")

    compativeis = 0
    for p in roms:
        nova, motivo = aplicar(p.read_bytes())
        print(f"{'nao' if motivo else 'sim'}  {p.name}" + (f"  ({MOTIVOS[motivo]})" if motivo else ""))
        if motivo:
            continue
        compativeis += 1
        if a.gravar:
            a.gravar.mkdir(parents=True, exist_ok=True)
            destino = a.gravar / f"{p.stem} [pause]{p.suffix}"
            if destino.exists():
                print(f"     ja existe, nao gravado: {destino}")
            else:
                destino.write_bytes(nova)
    print(f"\n{compativeis} de {len(roms)} compativeis")


if __name__ == "__main__":
    main()
