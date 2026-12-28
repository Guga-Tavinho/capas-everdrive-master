"""Instalacao da firmware pelo EDMS Cover Tools, com um cartao de mentira e um GitHub de mentira.

  python firmware.py CAMINHO/tools [--janela PASTA_DAS_FOTOS]
"""
import hashlib, json, os, sys, tempfile, time, urllib.error
from pathlib import Path

tools = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(tools)); sys.dont_write_bytecode = True
tmp = Path(tempfile.mkdtemp(prefix="edms-")); os.environ["EDMS_COVER_TOOLS_HOME"] = str(tmp / "casa")
import edms_firmware as F
falhas = total = 0


def ok(v, t):
    global falhas, total
    total += 1; falhas += not v
    print("  ok   " if v else "  FALHA", t)


REPO = tools.parent / "Firmware"
B = {"MSOS.mso": (REPO / "MSOS.mso").read_bytes(), **{n: (REPO / "SAVE" / n).read_bytes() for n in F.DATA_FILES}}
rede = {}; baixados = []; fora = [False]


def release(tag, arquivos, dia, **k):
    out = []
    for i, (n, d) in enumerate(arquivos.items()):
        url = f"https://exemplo.test/{tag}/{n}"; rede[url] = d
        out.append({"name": n, "size": len(d), "digest": "sha256:" + hashlib.sha256(d).hexdigest(), "browser_download_url": url, "state": "uploaded", "id": i + 1, "updated_at": dia})
    return {"tag_name": tag, "name": tag, "published_at": dia, "assets": out, "html_url": "https://exemplo.test/" + tag, **k}


class Resp:
    def __init__(s, d): s.d, s.p, s.headers = d, 0, {"Content-Length": str(len(d))}
    def read(s, n=None):
        r = s.d[s.p:] if n is None else s.d[s.p:s.p + n]; s.p += len(r); return r
    def __enter__(s): return s
    def __exit__(s, *a): pass


def urlopen(req, timeout=None):
    if fora[0]: raise urllib.error.URLError("sem internet")
    if req.full_url == F.API_URL: return Resp(json.dumps(lista).encode())
    baixados.append(req.full_url); return Resp(rede[req.full_url])


F.urllib.request.urlopen = urlopen
casa = tmp / "casa"; n = 0


def cartao():
    global n
    n += 1; c = tmp / f"cartao{n}"; c.mkdir(); return c


v1 = release("Firmware-1.0", {"MSOS.mso": b"um" * 9000}, "2026-12-09T00:00:00Z")
prog = release("EDMS-Cover-Tools-1.0", {"EDMS-Cover-Tools.exe": b"x"}, "2026-12-29T00:00:00Z")
v24 = release("Firmware-2.4", B, "2026-12-28T23:00:00Z")
novo = {k: v + b"novo" for k, v in B.items()}
v25 = release("Firmware-2.5", novo, "2027-02-01T00:00:00Z")

lista = [prog, v1]; f, de = F.fetch_firmware(casa); ok((f.version, de) == ((2, 4), "bundled"), "release mais antiga que a do programa: usa a do programa")
lista = [prog, v24, v1]; f, de = F.fetch_firmware(casa); ok((f.version, de, len(f.data)) == ((2, 4), "github", 2), "acha a 2.4 publicada com os dois arquivos da SAVE")
c = cartao(); (c / "Save").mkdir(); (c / "Save" / "Sonic.srm").write_bytes(b"meu save")
ok(F.card_status(f, c) == "missing", "cartao sem firmware")
r = F.install(f, F.download(f, casa), c, tmp / "rel"); ok(not baixados, "nao baixa de novo o que vem no programa")
ok(r["status"] == "new" and all((c / ("" if k == "MSOS.mso" else "SAVE") / k).read_bytes() == v for k, v in B.items()), "copiou os tres arquivos")
ok((c / "Save" / "Sonic.srm").read_bytes() == b"meu save" and sorted(p.name for p in c.iterdir()) == ["MSOS.mso", "Save"] and len(list((c / "Save").iterdir())) == 3, "saves intactos, sem pasta repetida nem .tmp")
ok(F.card_status(f, c) == "same", "cartao em dia"); ok(F.install(f, F.download(f, casa), c, tmp / "rel")["status"] == "same", "instalar de novo nao muda nada")
(c / "Save" / "cheats-jogos.dat").write_bytes(b"meus cheats"); ok(F.card_status(f, c) == "data", "avisa que a pasta SAVE esta diferente")
r = F.install(f, F.download(f, casa), c, tmp / "rel"); ok((r["backup"] / "cheats-jogos.dat").read_bytes() == b"meus cheats" and F.card_status(f, c) == "same", "guarda a lista de cheats que estava no cartao")
(c / "Save" / "save-states.dat").unlink(); ok(F.card_status(f, c) == "data", "avisa que falta um arquivo"); F.install(f, F.download(f, casa), c); ok(F.card_status(f, c) == "same", "repoe o que faltava")
c = cartao(); F.install(f, F.download(f, casa), c); ok((c / "SAVE" / "save-states.dat").is_file(), "cria a pasta SAVE")
lista = [v25, v24, v1]; f, de = F.fetch_firmware(casa); ok((f.version, de) == ((2, 5), "github"), "release mais nova: usa a do GitHub")
passos = []; l = F.download(f, casa, lambda a, b: passos.append((a, b))); ok(len(baixados) == 3 and [p.name for p in l] == list(novo), "baixa os tres")
ok(passos == sorted(passos) and passos[-1][0] == passos[-1][1] == sum(map(len, novo.values())), "barra de progresso vai ate o fim")
F.install(f, l, c); ok(F.card_status(f, c) == "same" and (c / "MSOS.mso").read_bytes() == novo["MSOS.mso"], "atualiza de 2.4 para 2.5")
fora[0] = True; g, de = F.fetch_firmware(casa); ok((g.version, de, g.files == f.files) == ((2, 5), "cache", True), "sem internet: ultima consultada")
baixados.clear(); ok(F.download(g, casa) == l and not baixados, "sem internet: usa o que ja baixou")
g, de = F.fetch_firmware(tmp / "nova"); ok((g.version, de) == ((2, 4), "bundled"), "sem internet e sem nada baixado: a do programa")
(tmp / "velha").mkdir(); (tmp / "velha" / F.CACHE_FILE).write_text(json.dumps({"file": "MSOS.mso", "size": 32768, "sha256": "", "url": "u", "date": "2026-12-09", "release": "Firmware V 1.0", "tag": "Firmware-1.0", "page": "", "asset_id": 1}))
g, de = F.fetch_firmware(tmp / "velha"); ok((g.version, de) == ((2, 4), "bundled"), "consulta guardada pelo programa 1.0")
fora[0] = False; rede[v25["assets"][1]["browser_download_url"]] = b"estragado"; c = cartao()
try: F.install(f, F.download(f, tmp / "outra"), c); ok(False, "arquivo estragado")
except F.OnlineError as e: ok(e.code == "fw_bad" and not list(c.iterdir()), "arquivo estragado: recusa e nao mexe no cartao")
lista = [v1]; F._bundled_dir = lambda: tmp / "nada"; f, de = F.fetch_firmware(tmp / "x"); ok((f.version, de, f.data) == ((1, 0), "github", []), "release so com o MSOS.mso continua valendo")
c = cartao(); F.install(f, F.download(f, tmp / "x"), c); ok([p.name for p in c.iterdir()] == ["MSOS.mso"], "nesse caso so copia o MSOS.mso")
ok(F.card_root(c) == c, "pasta comum: usa a propria pasta")

if "--janela" in sys.argv:
    fotos = Path(sys.argv[sys.argv.index("--janela") + 1]); fotos.mkdir(parents=True, exist_ok=True)
    F._bundled_dir = lambda: REPO; lista = [prog, v24, v1]
    import ctypes, tkinter as tk
    from PIL import ImageGrab
    import edms_cover_tools_gui as G
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
    G.removable_drives = lambda: []
    msgs = []; G.messagebox.askyesno = lambda t, m, **k: msgs.append(m) or True
    for q in ("showinfo", "showerror", "showwarning"): setattr(G.messagebox, q, lambda t, m, q=q, **k: msgs.append(q + ": " + m))
    root = tk.Tk(); erros = []; root.report_callback_exception = lambda *a: erros.append(a); app = G.App(root)

    def roda(cond, s=15):
        t = time.time()
        while time.time() - t < s and not cond(): root.update(); time.sleep(.01)
        for _ in range(10): root.update(); time.sleep(.02)

    c = cartao(); (c / "Jogos").mkdir(); (c / "Jogos" / "Teste (UE).sms").write_bytes(bytes(32768))
    app.rom_var.set(str(c)); app.on_paths_changed(); roda(lambda: not app.busy); app.show_page("firmware"); roda(lambda: app.fw is not None)
    for lg, w, h in (("en", 1000, 620), ("es", 1000, 620), ("pt", 1000, 620), ("pt", 1225, 757)):
        root.geometry(f"{w}x{h}"); app.set_language("en"); app.set_language(lg); app.show_page("firmware"); roda(lambda: not app.fw_loading, 5)
        root.lift(); roda(lambda: False, .3); ImageGrab.grab(window=root.winfo_id()).save(fotos / f"firmware-{lg}-{w}.png")
        pg = app.pages["firmware"]; ok(pg.winfo_reqheight() <= pg.winfo_height() and pg.winfo_reqwidth() <= pg.winfo_width(), f"{lg}: a pagina cabe em {w}x{h} ({pg.winfo_reqwidth()}x{pg.winfo_reqheight()} em {pg.winfo_width()}x{pg.winfo_height()})")
    app.action_fw_install(); roda(lambda: len(msgs) > 1 and not app.busy); print("   " + "\n   ".join("\n".join(msgs).split("\n")))
    ok(F.card_status(app.fw, c) == "same" and "SAVE\\cheats-jogos.dat" in msgs[0] and msgs[1].startswith("showinfo"), "instala pelo botao")
    root.lift(); roda(lambda: False, .3); ImageGrab.grab(window=root.winfo_id()).save(fotos / "firmware-instalada.png"); ok(not erros, f"sem erros na janela {erros[:1]}"); root.destroy()
print("total", total, "| falhas", falhas); sys.exit(falhas > 0)
