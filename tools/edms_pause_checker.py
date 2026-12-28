"""EDMS Pause: mostra quais jogos do cartao SD aceitam o pause pelo controle.

Usa a mesma regra da firmware (pause_patch.py). So le o cartao, nunca grava nele.
"""

from __future__ import annotations

import csv
import ctypes
import os
import queue
import stat
import sys
import threading
import tkinter as tk
import zlib
from dataclasses import dataclass
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import pause_patch

APP_NAME = "EDMS Pause"
EXTENSOES = pause_patch.EXTENSOES | {".gg"}
PASTAS_IGNORADAS = {"system volume information", "$recycle.bin"}

SIM, NAO, GG = "sim", "nao", "gg"
ROTULO = {SIM: "Sim", NAO: "Não", GG: "Game Gear"}
EXPLICACAO = {
    "pequeno": "Arquivo pequeno demais ou incompleto",
    "grande": "Maior que 1 MB: o EverDrive não abre",
    "sem_rotina": "O jogo não tem rotina de pause",
    "interrupcao": "A firmware não reconhece o início do jogo",
    "sem_espaco": "Não há espaço livre seguro na ROM",
    "confere": "O jogo confere a própria ROM e não abre se ela mudar",
    "quebra": "Não abre com o pause ligado: desligue a opção no menu",
    "congela": "Funciona: a firmware congela o jogo inteiro",
    "ja_tem": "Esta cópia já tem o pause gravado",
    "gg": "Jogo de Game Gear: a firmware não altera",
    "leitura": "Não foi possível ler o arquivo",
}
# excecoes vistas no emulador, pelo crc32 dos primeiros 32 KB (sem o cabecalho do dump)
CONHECIDOS = {
    0xF691F9C7: "quebra",  # Sega BASIC Level 2
}

FUNDO, CARTAO, BORDA = "#fafafb", "#ffffff", "#e2e4e9"
TEXTO, SUAVE, BARRA, AZUL = "#1e2128", "#646a76", "#1c1f26", "#007acc"
COR = {SIM: "#1e8449", NAO: "#c0392b", GG: "#646a76"}


@dataclass
class Jogo:
    nome: str
    pasta: str
    situacao: str
    motivo: str = ""
    menu: bool = False  # segurar 5 segundos volta ao menu do EverDrive

    @property
    def volta(self) -> str:
        return "" if self.situacao != SIM else "Sim" if self.menu else "Não"


def cartoes() -> list[str]:
    """Unidades removiveis com disco."""
    achados: list[str] = []
    try:
        k32 = ctypes.windll.kernel32
        antigo = k32.SetErrorMode(1)  # sem janela "insira um disco"
        try:
            mascara = k32.GetLogicalDrives()
            for i in range(26):
                raiz = f"{chr(65 + i)}:\\"
                if mascara >> i & 1 and k32.GetDriveTypeW(raiz) == 2 and os.path.isdir(raiz):
                    achados.append(raiz)
        finally:
            k32.SetErrorMode(antigo)
    except (AttributeError, OSError):
        pass
    return achados


def _oculto(e: os.DirEntry) -> bool:
    if e.name.startswith("."):
        return True
    try:
        return bool(getattr(e.stat(follow_symlinks=False), "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_HIDDEN)
    except OSError:
        return False


def listar_roms(raiz: Path, cancelado=lambda: False) -> tuple[list[Path], list[str]]:
    """ROMs de todas as pastas, como o EverDrive ve (sem ocultos), e pastas ilegiveis."""
    roms: list[Path] = []
    erros: list[str] = []
    pendentes = [raiz]
    while pendentes and not cancelado():
        pasta = pendentes.pop()
        try:
            itens = list(os.scandir(pasta))
        except OSError:
            erros.append(str(pasta))
            continue
        for e in itens:
            if _oculto(e):
                continue
            if e.is_dir(follow_symlinks=False):
                if e.name.lower() not in PASTAS_IGNORADAS:
                    pendentes.append(Path(e.path))
            elif os.path.splitext(e.name)[1].lower() in EXTENSOES:
                roms.append(Path(e.path))
    return roms, erros


def verificar(rom: Path, raiz: Path) -> Jogo:
    pasta = str(rom.parent.relative_to(raiz))
    pasta = "(raiz)" if pasta == "." else pasta
    if rom.suffix.lower() == ".gg":
        return Jogo(rom.name, pasta, GG, "gg")
    try:
        with open(rom, "rb") as f:
            inicio = f.read(pause_patch.TAM_LEITURA)
            tamanho = f.seek(0, 2)
    except OSError:
        return Jogo(rom.name, pasta, NAO, "leitura")
    menu = False
    _, motivo = pause_patch.analisar(inicio, tamanho)
    if motivo is None:
        base = pause_patch.cabecalho(tamanho)
        rom_32k = inicio[base:base + 0x8000]
        motivo = CONHECIDOS.get(zlib.crc32(rom_32k))
        menu, congela = pause_patch.escolha_da_firmware(rom_32k, tamanho - base)
        if motivo is None and congela:
            motivo = "congela"
    return Jogo(rom.name, pasta, SIM if motivo in (None, "ja_tem", "congela") else NAO, motivo or "", menu)


def salvar_csv(destino: Path, jogos: list[Jogo]) -> None:
    with open(destino, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["Jogo", "Pause", "Volta ao menu", "Pasta", "Observação"])
        for j in jogos:
            w.writerow([j.nome, ROTULO[j.situacao], j.volta, j.pasta, EXPLICACAO.get(j.motivo, "")])


class App:
    COLUNAS = (("nome", "Jogo", 340), ("situacao", "Pause", 80), ("volta", "Volta ao menu", 110), ("pasta", "Pasta", 150),
               ("motivo", "Observação", 300))

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.escala = root.winfo_fpixels("1i") / 96
        self.jogos: list[Jogo] = []
        self.raiz: Path | None = None
        self.vez = 0  # leitura atual; as anteriores sao descartadas
        self.lendo = False
        self.fila: queue.Queue = queue.Queue()
        self.filtro = tk.StringVar(value="todos")
        self.busca = tk.StringVar()
        self.unidade = tk.StringVar()
        self.resumo = tk.StringVar()
        self.aviso = tk.StringVar()
        self.ordem = ("nome", False)

        root.title(APP_NAME)
        root.configure(bg=FUNDO)
        root.geometry(f"{self.s(1010)}x{self.s(660)}")
        root.minsize(self.s(760), self.s(460))
        self._estilo()
        self._montar()
        self.busca.trace_add("write", lambda *_: self.mostrar())
        root.after(50, self._receber)
        self.atualizar_cartoes()

    def s(self, v: float) -> int:
        return round(v * self.escala)

    def _estilo(self) -> None:
        st = ttk.Style(self.root)
        st.theme_use("clam")
        st.configure(".", font=("Segoe UI", 10), background=FUNDO, foreground=TEXTO)
        st.configure("TButton", padding=(self.s(12), self.s(5)), background="#e9ecf1", bordercolor=BORDA, relief="flat")
        st.map("TButton", background=[("active", "#dde1e8")], foreground=[("disabled", "#a0a5b0")])
        st.configure("Filtro.Toolbutton", padding=(self.s(12), self.s(5)), background="#e9ecf1")
        st.map("Filtro.Toolbutton", background=[("selected", AZUL), ("active", "#dde1e8")], foreground=[("selected", "#ffffff")])
        st.configure("Treeview", background=CARTAO, fieldbackground=CARTAO, rowheight=self.s(25), bordercolor=BORDA)
        st.configure("Treeview.Heading", font=("Segoe UI Semibold", 10), background="#eef0f4", relief="flat", padding=self.s(4))
        st.map("Treeview", background=[("selected", "#d6e8f8")], foreground=[])
        st.configure("Horizontal.TProgressbar", background=AZUL, troughcolor="#e9ecf1", bordercolor=FUNDO)

    def _montar(self) -> None:
        topo = tk.Frame(self.root, bg=BARRA)
        topo.pack(fill="x")
        tk.Label(topo, text="Pause pelo controle", font=("Segoe UI Semibold", 15), bg=BARRA, fg="#ffffff").pack(
            anchor="w", padx=self.s(18), pady=(self.s(12), 0))
        tk.Label(topo, text="Veja quais jogos do cartão SD pausam com cima + 1 + 2 e voltam ao menu segurando 5 segundos. O cartão só é lido.",
                 font=("Segoe UI", 10), bg=BARRA, fg="#b6bcc8").pack(anchor="w", padx=self.s(18), pady=(0, self.s(12)))

        corpo = tk.Frame(self.root, bg=FUNDO)
        corpo.pack(fill="both", expand=True, padx=self.s(18), pady=self.s(14))

        linha = tk.Frame(corpo, bg=FUNDO)
        linha.pack(fill="x")
        tk.Label(linha, text="Cartão SD:", bg=FUNDO, fg=TEXTO, font=("Segoe UI", 10)).pack(side="left")
        self.combo = ttk.Combobox(linha, textvariable=self.unidade, state="readonly", width=34)
        self.combo.pack(side="left", padx=self.s(8))
        self.combo.bind("<<ComboboxSelected>>", lambda _e: self.ler(Path(self.unidade.get())))
        ttk.Button(linha, text="Atualizar", command=self.atualizar_cartoes).pack(side="left")
        ttk.Button(linha, text="Escolher pasta…", command=self.escolher).pack(side="left", padx=self.s(8))

        tk.Label(corpo, textvariable=self.resumo, bg=FUNDO, fg=TEXTO, font=("Segoe UI Semibold", 13), anchor="w").pack(
            fill="x", pady=(self.s(14), 0))
        self.progresso = ttk.Progressbar(corpo, mode="determinate")
        self.progresso.pack(fill="x", pady=(self.s(6), self.s(8)))

        filtros = tk.Frame(corpo, bg=FUNDO)
        filtros.pack(fill="x", pady=(0, self.s(8)))
        self.botoes_filtro = {}
        for valor in ("todos", SIM, NAO, GG):
            b = ttk.Radiobutton(filtros, value=valor, variable=self.filtro, style="Filtro.Toolbutton", command=self.mostrar)
            b.pack(side="left", padx=(0, self.s(4)))
            self.botoes_filtro[valor] = b
        ttk.Entry(filtros, textvariable=self.busca, width=26).pack(side="right")
        tk.Label(filtros, text="Procurar:", bg=FUNDO, fg=SUAVE, font=("Segoe UI", 10)).pack(side="right", padx=self.s(6))

        rodape = tk.Frame(corpo, bg=FUNDO)
        rodape.pack(side="bottom", fill="x", pady=(self.s(10), 0))
        self.botao_csv = ttk.Button(rodape, text="Salvar lista…", command=self.exportar, state="disabled")
        self.botao_csv.pack(side="right")
        tk.Label(rodape, textvariable=self.aviso, bg=FUNDO, fg=SUAVE, font=("Segoe UI", 9), justify="left", anchor="w",
                 wraplength=self.s(760)).pack(side="left", fill="x")

        quadro = tk.Frame(corpo, bg=BORDA)
        quadro.pack(fill="both", expand=True)
        self.tabela = ttk.Treeview(quadro, columns=[c[0] for c in self.COLUNAS], show="headings", selectmode="browse")
        barra = ttk.Scrollbar(quadro, orient="vertical", command=self.tabela.yview)
        self.tabela.configure(yscrollcommand=barra.set)
        barra.pack(side="right", fill="y")
        self.tabela.pack(side="left", fill="both", expand=True)
        for chave, titulo, largura in self.COLUNAS:
            self.tabela.heading(chave, text=titulo, anchor="w", command=lambda c=chave: self.ordenar(c))
            self.tabela.column(chave, width=self.s(largura), anchor="w", stretch=chave in ("nome", "motivo"))
        for situacao, cor in COR.items():
            self.tabela.tag_configure(situacao, foreground=cor)
        self._contadores()

    # -- cartao

    def atualizar_cartoes(self) -> None:
        achados = cartoes()
        self.combo["values"] = achados
        if self.raiz and self.raiz.is_dir():
            self.ler(self.raiz)
        elif achados:
            self.ler(Path(achados[0]))
        else:
            self.vez += 1
            self.lendo, self.raiz, self.jogos = False, None, []
            self.unidade.set("")
            self.progresso["value"] = 0
            self.aviso.set("")
            self.mostrar()
            self.resumo.set("Coloque o cartão SD no computador e clique em Atualizar.")

    def escolher(self) -> None:
        pasta = filedialog.askdirectory(parent=self.root, title="Escolha o cartão SD ou a pasta dos jogos", mustexist=True)
        if pasta:
            self.ler(Path(pasta))

    def ler(self, raiz: Path) -> None:
        self.vez += 1
        self.raiz, self.jogos, self.lendo = raiz, [], True
        self.unidade.set(str(raiz))
        self.combo.selection_clear()
        self.progresso.configure(value=0, maximum=1)
        self.aviso.set("")
        self.mostrar()
        self.resumo.set("Procurando os jogos…")
        threading.Thread(target=self._ler, args=(self.vez, raiz), daemon=True).start()

    def _ler(self, vez: int, raiz: Path) -> None:
        def cancelado() -> bool:
            return vez != self.vez

        try:
            roms, erros = listar_roms(raiz, cancelado)
            jogos = []
            for i, rom in enumerate(roms):
                if cancelado():
                    return
                jogos.append(verificar(rom, raiz))
                if i % 5 == 0:
                    self.fila.put((vez, "andamento", (i + 1, len(roms))))
            self.fila.put((vez, "pronto", (jogos, erros)))
        except Exception as e:  # cartao retirado no meio, por exemplo
            self.fila.put((vez, "erro", str(e)))

    def _receber(self) -> None:
        try:
            while True:
                vez, tipo, dados = self.fila.get_nowait()
                if vez != self.vez:
                    continue
                if tipo == "andamento":
                    self.progresso.configure(value=dados[0], maximum=dados[1])
                    self.resumo.set(f"Lendo jogo {dados[0]} de {dados[1]}…")
                elif tipo == "pronto":
                    self._pronto(*dados)
                else:
                    self.lendo = False
                    self.resumo.set("Não foi possível ler o cartão.")
                    self.aviso.set(dados)
        except queue.Empty:
            pass
        self.root.after(50, self._receber)

    def _pronto(self, jogos: list[Jogo], erros: list[str]) -> None:
        self.lendo = False
        self.jogos = jogos
        self.progresso.configure(value=1, maximum=1)
        self.mostrar()
        master = [j for j in jogos if j.situacao != GG]
        sim = sum(j.situacao == SIM for j in master)
        menu = sum(j.situacao == SIM and j.menu for j in master)
        ilegiveis = sum(j.motivo == "leitura" for j in jogos)
        if erros and not jogos:
            self.resumo.set("Não foi possível ler o cartão. Ele ainda está no computador?")
        elif not jogos:
            self.resumo.set("Nenhum jogo encontrado aqui.")
        elif not master:
            self.resumo.set("Só há jogos de Game Gear aqui.")
        else:
            self.resumo.set(f"{sim} de {len(master)} jogos aceitam o pause, e {menu} também voltam ao menu")
        texto = "“Sim” quer dizer que a firmware consegue colocar o pause no jogo. Só jogando dá para ter certeza de que tudo fica normal."
        if erros:
            texto = f"Não foi possível ler {len(erros)} pasta(s): {', '.join(erros[:3])}. " + texto
        if ilegiveis:
            texto = f"{ilegiveis} jogo(s) não puderam ser lidos e aparecem como “Não”. Confira o cartão e clique em Atualizar. " + texto
        self.aviso.set(texto if jogos else "")

    # -- lista

    def _contadores(self) -> None:
        n = {k: sum(j.situacao == k for j in self.jogos) for k in ROTULO}
        self.botoes_filtro["todos"]["text"] = f"Todos ({len(self.jogos)})"
        self.botoes_filtro[SIM]["text"] = f"Dá para pausar ({n[SIM]})"
        self.botoes_filtro[NAO]["text"] = f"Não dá ({n[NAO]})"
        self.botoes_filtro[GG]["text"] = f"Game Gear ({n[GG]})"

    def visiveis(self) -> list[Jogo]:
        filtro, palavras = self.filtro.get(), self.busca.get().casefold().split()
        lista = [j for j in self.jogos if filtro in ("todos", j.situacao) and all(p in j.nome.casefold() for p in palavras)]
        campo, inverso = self.ordem
        lista.sort(key=lambda j: j.nome.casefold())
        if campo == "situacao":
            lista.sort(key=lambda j: (SIM, NAO, GG).index(j.situacao), reverse=inverso)
        else:
            lista.sort(key=lambda j: getattr(j, campo).casefold(), reverse=inverso)
        return lista

    def mostrar(self) -> None:
        self._contadores()
        self.tabela.delete(*self.tabela.get_children())
        for j in self.visiveis():
            self.tabela.insert("", "end", tags=(j.situacao,), values=(j.nome, ROTULO[j.situacao], j.volta, j.pasta, EXPLICACAO.get(j.motivo, "")))
        self.botao_csv["state"] = "normal" if self.jogos else "disabled"

    def ordenar(self, campo: str) -> None:
        self.ordem = (campo, self.ordem[0] == campo and not self.ordem[1])
        self.mostrar()

    def exportar(self) -> None:
        destino = filedialog.asksaveasfilename(parent=self.root, title="Salvar lista", defaultextension=".csv",
                                               initialfile="jogos-pause.csv", filetypes=[("Planilha CSV", "*.csv")])
        if not destino:
            return
        try:
            salvar_csv(Path(destino), self.visiveis())
        except OSError as e:
            messagebox.showerror(APP_NAME, f"Não foi possível salvar a lista.\n\n{e}", parent=self.root)


def main() -> None:
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except (AttributeError, OSError):
        pass
    root = tk.Tk()
    try:
        root.iconbitmap(str(Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent)) / "app.ico"))
    except tk.TclError:
        pass
    app = App(root)
    if len(sys.argv) > 1:
        app.ler(Path(sys.argv[1]))
    root.mainloop()


if __name__ == "__main__":
    main()
