"""Cria o SAVE/cheats-jogos.dat, que a firmware le para mostrar os cheats de cada jogo.

  python cheats_dat.py PASTA_DAS_ROMS --fichas save-states.dat [--saida cheats-jogos.dat]

Le os codigos em cheats.txt (escolhidos a mao, vem primeiro), em cheats-libretro.txt (a colecao) e em
cheats-extras.txt (acrescentados depois, vem no fim), e procura os jogos na pasta. As ROMs so sao lidas. Cada versao de um jogo entra separada, porque o
lugar que sobra para os cheats e os enderecos mudam de uma para a outra.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # o pause_patch.py fica em tools/
import pause_patch as P
from traducao import prio

AQUI = Path(__file__).resolve().parent
MAX_CHEATS = 18  # CHEAT_MAX em os_msed.c
MAX_RAM = 48  # CHEAT_RAM: o que cabe no hook
MAX_UM = 24  # CHEAT_UM: codigo de um cheat so
MAX_ROM = 64  # CHEAT_ROM
MAX_NOME = 24
NAO_CONFERE = "o byte original nao confere"


def soma(b):
    h = 0
    for c in b:
        h = ((h << 1 | h >> 15) & 0xFFFF) ^ c
    return h


def chave(r):
    """Como a firmware reconhece o jogo: as somas dos setores 0 e 63."""
    return soma(r[:0x200]), soma(r[0x7E00:0x8000]) if len(r) >= 0x8000 else 0


def ler_codigo(c):
    """('ram', endereco, valor), ('rom', endereco, valor, original ou None) ou ('busca', antes, valor, original).
    'busca*' troca em todos os lugares."""
    if re.fullmatch(r"00[C-F][0-9A-F]{5}", c):
        return "ram", int(c[2:6], 16), int(c[6:], 16)
    m = re.fullmatch(r"BUSCA(\*?):((?:[0-9A-F]{2})+)\[([0-9A-F]{2})>([0-9A-F]{2})\]", c)
    if m:
        return "busca" + m[1], bytes.fromhex(m[2]), int(m[4], 16), int(m[3], 16)
    m = re.fullmatch(r"([0-9A-F]{3})-([0-9A-F]{3})(?:-([0-9A-F]{3}))?", c)
    if not m:
        raise ValueError(f"codigo nao reconhecido: {c}")
    d = m[1] + m[2]
    original = None
    if m[3]:
        x = int(m[3][0] + m[3][2], 16)
        original = (x >> 2 | x << 6 & 0xFF) ^ 0xBA
    return "rom", (int(d[5], 16) ^ 15) << 12 | int(d[2:5], 16), int(d[:2], 16), original


REGIOES = {"UE": "USA Europe", "BR": "Brazil", "J": "Japan", "U": "USA", "E": "Europe", "K": "Korea", "Korean": "Korea",
           "World": "USA Europe Japan Brazil"}


def regioes(texto):
    o = set()
    for x in re.findall(r"\b(?:USA|Europe|Brazil|Japan|Korean?|World|UE|BR|J|U|E|K)\b", texto):
        o |= set(REGIOES.get(x, x).split())
    return o


def norm(s):
    """Junta as varias formas de escrever o mesmo titulo."""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"^(.*), (the|a|an|as|os|o)\b", r"\2 \1", s).replace("&", " and ").replace("'", "")
    s = re.sub(r"\b(the|disneys|a|an)\b", " ", s)
    for r, n in (("iii", "3"), ("ii", "2"), ("iv", "4")):
        s = re.sub(rf"\b{r}\b", n, s)
    return "".join(re.findall("[a-z0-9]+", s))


def ler_texto(caminho):
    """[(nomes, regioes ou None, [(nome do cheat, [codigos])])]"""
    lista = []
    for n, linha in enumerate(caminho.read_text(encoding="utf8").splitlines(), 1):
        linha = linha.strip()
        if not linha or linha[0] == "#":
            continue
        try:
            if linha[0] == "[":
                nomes, _, reg = linha.strip("[]").partition("@")
                lista.append(([norm(x) for x in nomes.split("|")], reg.strip() == "sempre" or regioes(reg) or None, []))
                continue
            codigos, nome = linha.split(None, 1)
            if not nome.isascii() or len(nome) > MAX_NOME:
                raise ValueError(f"nome com acento ou com mais de {MAX_NOME} letras")
            lista[-1][2].append((nome, [ler_codigo(c) for c in codigos.upper().split("+")]))
        except (ValueError, IndexError) as e:
            sys.exit(f"{caminho.name}, linha {n}: {e}")
    return lista


def enderecos(r):
    """Enderecos da RAM que o codigo do jogo usa: direto, ou por ix/iy mais um deslocamento."""
    usa = set()
    for m in re.finditer(rb"(?=(?:[\x01\x11\x21\x31\x22\x2a\x32\x3a]|\xed[\x43\x4b\x53\x5b\x73\x7b])(..))", r, re.S):
        a = m[1][0] | m[1][1] << 8
        usa |= {a, a + 1}
    for b in (b"\xdd", b"\xfd"):
        base = {m[1][0] | m[1][1] << 8 for m in re.finditer(b + rb"\x21(..)", r, re.S)}
        des = {m[1][0] for m in re.finditer(b + rb"[\x46\x4e\x56\x5e\x66\x6e\x7e\x70-\x77\x34-\x36\xcb\x86\x8e\x96\x9e\xa6\xae\xb6\xbe](.)", r, re.S)}
        usa |= {x + y for x in base if 0xC000 <= x < 0xE000 for y in des if y < 128}
    return usa


def da_colecao(r, nome, secoes):
    """Os cheats da colecao que servem para esta versao, dos mais procurados para os menos."""
    usa, boas = enderecos(r), []
    aqui = regioes(" ".join(re.findall(r"\(([^)]*)\)", nome)))
    for _, reg, cheats in secoes:
        ram = [c for _, cs in cheats for c in cs if c[0] == "ram"]
        nota = sum(c[1] in usa for c in ram) / len(ram) if ram else 1
        mesma = reg is None or not aqui or bool(reg & aqui)
        # um byte pode coincidir por acaso em outra versao: a maioria dos codigos da lista tem de conferir
        rom = [remendo_rom(r, c)[1] != NAO_CONFERE for _, cs in cheats for c in cs if c[0] == "rom"]
        if sum(rom) < len(rom) * .6 or not mesma and len(rom) < 3:
            cheats = [c for c in cheats if all(x[0] == "ram" for x in c[1])]
        boas.append((mesma, nota, cheats))
    if any(mesma and nota >= .5 for mesma, nota, _ in boas):
        boas = [b for b in boas if b[0] and b[1] >= .5]
    else:
        boas = [b for b in boas if b[1] >= .9]
    o = []
    for mesma, nota, cheats in sorted(boas, key=lambda b: -b[1]):
        for n, cs in cheats:
            # sem referencia direta so entra se quase todo o resto da lista confere
            if mesma and nota >= .8 or all(c[0] != "ram" or c[1] in usa for c in cs):
                o.append((n, cs))
    # com o mesmo nome, primeiro os que trocam bytes: nao ocupam o hook nem gastam tempo
    return sorted(o, key=lambda c: (prio(c[0]) + (20 if c[0].endswith(" J2") else 0), c[0], c[1][0][0] == "ram"))


def dos_extras(r, secoes):
    """Os acrescentados que servem: o endereco tem de aparecer no codigo do jogo, menos nas secoes "@ sempre"."""
    usa = enderecos(r)
    return [(n, cs) for sempre, cheats in secoes for n, cs in cheats if sempre or all(c[0] != "ram" or c[1] in usa for c in cs)]


def ler_fichas(caminho):
    """{chave: [(posicao, bytes)]}: os remendos do save state, que tambem ocupam espaco."""
    d = caminho.read_bytes() if caminho else b""
    fichas = {}
    for bloco in range(0, len(d), 129 * 512):
        for i in range(128):
            k = d[bloco + i * 4:bloco + i * 4 + 4]
            f = d[bloco + (i + 1) * 512:bloco + (i + 2) * 512]
            if k == b"\xff" * 4 or len(k) < 4 or not f:
                continue
            p, rem = f[0], []
            while p < 512 and f[p]:
                n = f[p] & 127
                rem.append((f[p + 1] * 512 + (f[p] >> 7) * 256 + f[p + 2], f[p + 3:p + 3 + n]))
                p += 3 + n
            fichas[k[0] | k[1] << 8, k[2] | k[3] << 8] = rem
    return fichas


def remendo_miracle(r):
    """A correcao de cores de Alex Kidd in Miracle World, que a firmware ja tem: bi_est_remendo."""
    livre = r[0x7F96:0x7FD3] == b"\xff" * 61
    if r[8:16] == bytes.fromhex("7bd3bf7ad3bfc9ff") and r[0x13F:0x145] == bytes.fromhex("f5cff1d3bec9") and livre:
        return [(0x7F96, bytes([1]) * 61)]
    return []


def espaco(r, remendos):
    """Quantos bytes de cheats cabem no hook, sem perder a volta ao menu e o save state."""
    s = bytearray(r)
    for pos, b in remendos:
        s[pos:pos + len(b)] = b
    s = bytes(s[:0x8000])
    if P.analisar(s, len(r))[1]:
        return 0
    com_menu = P.montar_menu(s, len(r))
    cabe = (lambda n: P.montar_menu(s, len(r), n)) if com_menu else (lambda n: P.montar(s, n))
    n = 0
    while n < MAX_RAM and cabe(n + 1):
        n += 1
    return n


def codigo_ram(codigos):
    """ld a, valor / ld (endereco), a. O mesmo valor seguido nao precisa ser carregado de novo."""
    o, a = b"", None
    for c in codigos:
        if c[0] == "ram":
            if c[2] != a:
                a = c[2]
                o += bytes((0x3E, a)) if a else b"\xaf"
            o += bytes((0x32, c[1] & 0xFF, c[1] >> 8))
    return o


def remendo_rom(r, c):
    """Posicoes do arquivo que o Game Genie trocaria. So as dos primeiros 128 KB."""
    tipo, a, v, original = c
    if tipo[:5] == "busca":
        pos = [m.end() - 1 for m in re.finditer(re.escape(a + bytes((original,))), r)]
    else:
        fixo = a < 0x4000 or a < 0x8000 and not P.troca_slot1(r[:0x8000])
        bancos = [a >> 14] if fixo else range(1, max(2, (len(r) + 0x3FFF) // 0x4000))
        pos = [b * 0x4000 + (a & 0x3FFF) for b in bancos]
        if original is not None:
            pos = [p for p in pos if p < len(r) and r[p] == original]
    if tipo == "busca*":  # os que passam do alcance da firmware ficam como estao
        pos = [p for p in pos if p < 255 * 512]
        if pos:
            return b"".join(bytes((1 | (p >> 8 & 1) << 7, p >> 9, p & 0xFF, v)) for p in pos), None
    if len(pos) != 1:
        return None, "serve em mais de um lugar" if pos else NAO_CONFERE
    p = pos[0]
    if p >= 255 * 512 or 0x200 <= p < 0x400:  # o save state usa a soma do setor 1
        return None, "lugar que a firmware nao muda"
    return bytes((1 | (p >> 8 & 1) << 7, p >> 9, p & 0xFF, v)), None


def montar_itens(r, cheats, limite, avisos):
    """[(nome, codigo da RAM, remendos da ROM, setores que eles alcancam)]"""
    itens, rom, vistos = [], 0, {}
    for nome, codigos in cheats:
        curto = nome.removesuffix(" J1")
        if any(curto == i[0].removesuffix(" J1") for i in itens):
            continue
        a, b, erro, alcance = codigo_ram(codigos), b"", None, 1
        for c in codigos:
            if c[0] != "ram":
                x, erro = remendo_rom(r, c)
                if erro:
                    break
                b += x
                alcance = max(alcance, max(x[1::4]) + 1)
        if not erro and (a, b) in vistos:
            erro = f"igual a {vistos[a, b]}"
        if not erro and len(a) > min(limite, MAX_UM):
            erro = "sem espaco"
        if not erro and (len(itens) == MAX_CHEATS or rom + len(b) > MAX_ROM):
            erro = "cheats demais neste jogo"
        if erro:
            avisos.append(f"{nome}: {erro}")
            continue
        vistos[a, b] = nome
        rom += len(b)
        itens.append((nome, a, b, alcance))
    if not any(i[0].endswith(" J2") for i in itens):
        itens = [(i[0].removesuffix(" J1"), *i[1:]) for i in itens]
    return itens


def montar_setor(itens, limite, avisos):
    """Formato em osCheats, no os_msed.c."""
    while itens:
        larg = max(len(i[0]) for i in itens)
        s = bytes((max(i[3] for i in itens), limite))
        for nome, a, b, _ in itens:
            s += b"[ ] " + nome.ljust(larg).encode() + b"\0" + bytes((len(a),)) + a + bytes((len(b),)) + b
        s += b"\0"
        if len(s) <= 512:
            return s.ljust(512, b"\0")
        avisos.append(f"{itens[-1][0]}: cheats demais neste jogo")
        itens = itens[:-1]
    return None


def arquivo(jogos):
    """Um setor com as chaves de 128 jogos, os 128 setores deles, e assim por diante."""
    o, ks = b"", sorted(jogos)
    for i in range(0, len(ks), 128):
        parte = ks[i:i + 128]
        o += b"".join(bytes((a & 255, a >> 8, b & 255, b >> 8)) for a, b in parte).ljust(512, b"\xff")
        o += b"".join(jogos[k] for k in parte)
    return o


def main():
    ap = argparse.ArgumentParser(description="Cria o cheats-jogos.dat")
    ap.add_argument("roms", type=Path, help="pasta com os jogos")
    ap.add_argument("--cheats", type=Path, default=AQUI / "cheats.txt")
    ap.add_argument("--colecao", type=Path, default=AQUI / "cheats-libretro.txt")
    ap.add_argument("--extras", type=Path, default=AQUI / "cheats-extras.txt")
    ap.add_argument("--fichas", type=Path, help="o save-states.dat do cartao")
    ap.add_argument("--saida", type=Path, default=Path("cheats-jogos.dat"))
    ap.add_argument("--lista", type=Path, help="escreve tambem uma lista para ler, em .md")
    a = ap.parse_args()

    lista = ler_texto(a.cheats)
    colecao = ler_texto(a.colecao) if a.colecao.exists() else []
    extras = ler_texto(a.extras) if a.extras.exists() else []
    fichas = ler_fichas(a.fichas)
    versoes, limites, nomes, avs, jogos = {}, {}, {}, {}, []
    # O mesmo jogo pode estar em varias pastas com nomes diferentes, e versoes parecidas podem ter a mesma chave.
    # Valem os codigos de todos os nomes, e so entra o que serve para todos os arquivos da chave.
    grupos = {}
    for p in sorted(a.roms.rglob("*")):
        if p.suffix.lower() not in P.EXTENSOES or not p.is_file() or "[pause]" in p.stem:
            continue
        r = p.read_bytes()
        r = r[P.cabecalho(len(r)):]
        if r[0x7DF0:0x7DF8] == b"TMR SEGA" and r[0x7FF0:0x7FF8] != b"TMR SEGA":
            print(f"{p.name}: copia com defeito, faltam os primeiros 512 bytes")
        else:
            grupos.setdefault(chave(r), {}).setdefault(r, []).append(p)
    for k, copias in grupos.items():
        ps = [p for x in copias.values() for p in x]
        titulos = {norm(re.split(r"\s*[(\[]", p.stem)[0]) for p in ps} - {""}
        meus = [c for ns, _, cs in lista if titulos & set(ns) for c in cs]
        dela = [s for s in colecao if titulos & set(s[0])]
        # os acrescentados sao do Master System: o jogo de SG-1000 com o mesmo nome e outro programa
        sg = all(p.suffix.lower() == ".sg" for p in ps)
        mais = [(s[1] is True, s[2]) for s in extras if titulos & set(s[0]) and not sg]
        if not meus and not dela and not mais:
            continue
        nome, itens, limite, avisos = " ".join(dict.fromkeys(p.stem for p in ps)), None, MAX_RAM, []
        for r in copias:
            limite = min(limite, espaco(r, fichas.get(k, []) + remendo_miracle(r)))
        for r in copias:
            novos = montar_itens(r, meus + da_colecao(r, nome, dela) + dos_extras(r, mais), limite, avisos)
            itens = novos if itens is None else [i for i in itens if i in novos]
        versoes[k], limites[k], avs[k] = itens, limite, list(dict.fromkeys(avisos))
        nomes[k] = [(p.name, norm(re.split(r"\s*[(\[]", p.stem)[0])) for p in ps]
    setores, por_jogo, sem = {}, {}, {}
    for k in sorted(versoes, key=lambda k: nomes[k][0]):
        s = montar_setor(versoes[k], limites[k], avs[k])
        for n, base in nomes[k]:
            print(f"{n}: " + (f"{s.count(b'[ ] ')} cheats, espaco para {limites[k]} bytes" if s else "NENHUM CHEAT")
                  + (f" | fora: {'; '.join(avs[k])}" if avs[k] else ""))
            titulo = re.split(r"\s*[(\[]", n)[0]
            if s:
                por_jogo.setdefault(base, (titulo, []))[1].append((re.findall(rb"\[ \] ([^\0]*)", s), limites[k]))
            elif any("sem espaco" in x for x in avs[k]):
                sem[base] = titulo
        if s:
            setores[k] = s
            juntos = {base for _, base in nomes[k]}  # nomes diferentes do mesmo jogo contam uma vez so
            for j in [j for j in jogos if j & juntos]:
                juntos |= j
                jogos.remove(j)
            jogos.append(juntos)
    a.saida.write_bytes(arquivo(setores))
    if a.lista:
        o = ["# Cheats por jogo", "", f"São {len(jogos)} jogos. Alguns aparecem com mais de um nome, e em algumas versões do mesmo jogo a lista é menor.", "", "| Jogo | Cheats |", "|---|---|"]
        for titulo, vs in sorted(por_jogo.values(), key=lambda x: x[0].lower()):
            todos = dict.fromkeys(n.decode().strip() for ns, _ in sorted(vs, key=lambda v: -len(v[0])) for n in ns)
            o.append(f"| {titulo} | {', '.join(todos)} |")
        faltam = sorted((v for b, v in sem.items() if b not in por_jogo), key=str.lower)
        o += ["", "## Sem espaço", "", "Estes jogos têm códigos, mas não têm espaço livre para a firmware colocar os cheats:", "", ", ".join(faltam) + "."]
        a.lista.write_text("\n".join(o) + "\n", encoding="utf8")
    print(f"\n{len(setores)} versoes de {len(jogos)} jogos, {sum(s.count(b'[ ] ') for s in setores.values())} cheats em {a.saida}")


if __name__ == "__main__":
    main()
