"""Traz a colecao de cheats do libretro para cheats-libretro.txt, com os nomes em portugues.

  python importar_libretro.py PASTA_DO_LIBRETRO_DATABASE

A pasta e uma copia de https://github.com/libretro/libretro-database (basta a parte cht).
"""
import re
import sys
from pathlib import Path

from traducao import traduzir

AQUI = Path(__file__).resolve().parent
PASTAS = ("Sega - Master System - Mark III", "Sega - SG-1000")
CABECALHO = """\
# Cheats da colecao do projeto libretro: https://github.com/libretro/libretro-database (pasta cht)
# Licenca: Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0). Este arquivo segue a mesma licenca.
# Mudancas: nomes traduzidos, codigos separados por digito juntados em um cheat so, e sem os codigos que
# precisam ser preenchidos (??) ou desligados no meio do jogo.
#
# Feito por importar_libretro.py. Para acrescentar ou corrigir cheats, use o cheats.txt.
"""
# titulo na colecao: outro jeito de escrever
OUTROS = {
    "Alex Kidd - High-Tech World": ["Alex Kidd in High Tech World"],
    "Assault City": ["Assault City - Light Phaser Version"],
    "Astro Warrior _ Pit Pot": ["Astro Warrior & Pit Pot"],
    "Aventuras da TV Colosso, As": ["TV Colosso"],
    "Back to the Future Part III": ["Back to the Future 3"],
    "Baku Baku Animal": ["Baku Baku Animals"],
    "Champion Billiards": ["Champion Billards"],
    "Championship Lode Runner": ["Loderunner"],
    "Chouon Senshi Borgman": ["Borgman"],
    "Chuck Rock II - Son of Chuck": ["Chuck Rock 2"],
    "Double Target - Cynthia no Nemuri": ["Double Target"],
    "E-SWAT": ["E-SWAT - City Under Siege"],
    "Fire _ Forget II": ["Fire & Forget 2"],
    "Fire _ Ice": ["Fire & Ice"],
    "Geraldinho": ["Teddy Boy e Geraldinho"],
    "Hang On II": ["Hang-On 2"],
    "Hang-On _ Astro Warrior": ["Hang-On & Astro Warrior"],
    "Hang-On _ Safari Hunt": ["Hang-On & Safari Hunt"],
    "Hustle Chumy": ["Hustle Chummy"],
    "Marksman Shooting _ Trap Shooting": ["Marksman Shooting & Trap Shooting"],
    "Mick _ Mack as the Global Gladiators": ["Mick & Mack As The Global Gladiators"],
    "Nekkyuu Koushien": ["Nekyuu Kousien"],
    "Pitfall II - The Lost Caverns": ["Pitfall II"],
    "Putt _ Putter": ["Putt & Putter"],
    "Quest for the Shaven Yak Starring Ren Hoek _ Stimpy": ["Quest for the Shaven Yak Starring Ren Hoek & Stimpy"],
    "RoboCop versus The Terminator": ["Robocop vs. Terminator"],
    "Secret Command": ["Secret Commando"],
    "Sega-Galaga": ["Sega Galaga"],
    "Seishun Scandal": ["Seishyun Scandal"],
    "Solomon no Kagi - Oujo Rihita no Namida": ["Solomon no Kagi"],
    "Sukeban Deka II - Shoujo Tekkamen Densetsu": ["Sukeban Deka 2"],
    "Super Smash T.V.": ["Smash TV"],
    "T2 - The Arcade Game": ["Terminator 2 - The Arcade Game"],
    "Teddy Boy": ["Teddy Boy Blues"],
    "Tom and Jerry - The Movie": ["Tom and Jerry"],
    "WWF WrestleMania - Steel Cage Challenge": ["WWF Wrestlemania - Steel Cage Challenge"],
    "Wonder Boy in Monster World": ["Wonder Boy 5 - Wonder Boy in Monster World"],
    "Woody Pop - Shinjinrui no Block Kuzushi": ["Woody Pop"],
    "Xenon 2 - Megablast": ["Xenon 2"],
    "Ys - The Vanished Omens": ["Ancient Ys Vanished Omen"],
    "Zool - Ninja of the 'Nth' Dimension": ["Zool"],
}
# (comeco do titulo, regiao ou "", nome do cheat ou "" para todos os que escrevem na RAM): deram problema no teste
RUINS = [
    ("Altered Beast", "", ""),  # a abertura conta linhas: ver cheats.txt
    ("Addams Family", "", "Ter a chave do sotao"),  # o endereco e um contador: a tela fica recarregando
]


def codigos(c):
    """No formato do cheats.txt, ou None se nao serve."""
    o = []
    for x in re.split(r"[+ ]+", c.upper().strip()):
        if re.fullmatch(r"[0-9A-F]{3}-[0-9A-F]{3}-[0-9A-F]{3}", x):  # os de 6 digitos nao tem como conferir
            o.append(x)
            continue
        m = re.fullmatch(r"00([C-F][0-9A-F]{3})([0-9A-F]{2})", x.replace("-", "").replace(":", ""))
        if not m or int(m[1], 16) >= 0xFFFC:  # troca de banco
            return None
        a = int(m[1], 16)
        o.append(f"00{a - 0x2000 if a >= 0xE000 else a:04X}{m[2]}")
    return o


def main():
    raiz, o, jogos, total = Path(sys.argv[1]) / "cht", [CABECALHO], set(), 0
    for arq in sorted((f for p in PASTAS for f in (raiz / p).glob("*.cht")), key=lambda f: f.name.lower()):
        if "Rumbles" in arq.stem:
            continue
        campos = dict(re.findall(r'(cheat\d+_\w+)\s*=\s*"([^"\n]*)"', arq.read_text(encoding="utf8", errors="replace")))
        cheats = {}
        for i in range(400):
            c = codigos(campos.get(f"cheat{i}_code", "")) if f"cheat{i}_code" in campos else None
            t = traduzir(campos.get(f"cheat{i}_desc", "")) if c else None
            if not t or not t[0]:
                continue
            nome, ordem, junta = t
            if any(arq.stem.startswith(j) and g in arq.stem and (n == nome or not n and c[0][:2] == "00" and len(c[0]) == 8) for j, g, n in RUINS):
                continue
            if nome == "Escolher fase" and len(c[0]) == 8:  # fixaria a fase o tempo todo
                continue
            if junta and nome in cheats and cheats[nome][2]:
                cheats[nome][1].extend(x for x in c if x not in cheats[nome][1])
            else:
                while nome in cheats:  # outro codigo com o mesmo nome: o gerador escolhe
                    nome += "\0"
                cheats[nome] = [ordem, c, junta]
        if not cheats:
            continue
        base = re.split(r"\s*\(", arq.stem)[0]
        nomes = list(dict.fromkeys([base.replace("_", "/")] + re.split(r"\s*_\s*", base) + OUTROS.get(base, [])))
        o.append(f"\n[{' | '.join(nomes)} @ {', '.join(re.findall(r'[(]([^)]*)[)]', arq.stem))}]")
        for nome, (_, c, _) in sorted(cheats.items(), key=lambda x: x[1][0]):
            if len(c) <= 8:
                o.append(f"{'+'.join(c)} {nome.rstrip(chr(0))}")
                total += 1
        jogos.add(base)
    (AQUI / "cheats-libretro.txt").write_text("\n".join(o) + "\n", encoding="utf8")
    print(f"{total} cheats de {len(jogos)} jogos")


if __name__ == "__main__":
    main()
