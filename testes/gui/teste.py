import sys,time,shutil,subprocess,csv,hashlib
from pathlib import Path
here=Path(__file__).parent; sys.path.insert(0,sys.argv[1])
import edms_pause_checker as c, tkinter as tk
from PIL import ImageGrab
card=here/'cartao'; shutil.rmtree(card,ignore_errors=True)
emu=here.parent/'emu'/'cmp'/'in'; alex=Path(sys.argv[2])
esp={}
def put(rel,data,sit,mot):
    p=card/rel; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(data); esp[p.name]=(sit,mot)
r=[(emu/f'{i}.sms').read_bytes() for i in range(12)]
put('Alex Kidd in Miracle World (BR).sms',alex.read_bytes(),'sim','')
for i in range(150): put(f'A-M/Jogo de teste {i:03d}.sms',r[i%6 if i%6!=5 else 0],'sim','')
for i in range(150): put(f'N-Z/Ação & aventura {i:03d}.sms',r[5+i%3],'nao',('sem_espaco','interrupcao','sem_rotina')[i%3])
put('N-Z/Sub/Pasta funda.SG',r[8],'sim','')
put('Troca banco.sms',r[10],'nao','sem_espaco')
put('Sonic.gg',r[0],'gg','gg'); put('Vazio.sms',b'','nao','pequeno'); put('Curto.sms',b'\xc3'*100,'nao','pequeno')
put('Enorme.sms',bytes(0x100200),'nao','grande')
put('Alex [pause].sms',c.pause_patch.aplicar(alex.read_bytes())[0],'sim','ja_tem')
for n in ('._Lixo.sms','capa.cov','leia.txt','System Volume Information/x.sms'):
    p=card/n; p.parent.mkdir(exist_ok=True); p.write_bytes(r[0])
h=card/'oculto.sms'; h.write_bytes(r[0]); subprocess.run(['attrib','+h',str(h)],check=True)
ass=lambda: hashlib.sha1(b''.join(str(p).encode()+p.read_bytes()+str(p.stat().st_mtime_ns).encode() for p in sorted(card.rglob('*')) if p.is_file())).hexdigest()
antes=ass(); falhas=0
def ok(v,t):
    global falhas; print('  ok   ' if v else '  FALHA',t); falhas+=not v
try: c.ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception: pass
c.cartoes=lambda:[]
root=tk.Tk(); erros=[]; root.report_callback_exception=lambda *a:erros.append(a)
app=c.App(root); root.update(); ok('Coloque o cartão' in app.resumo.get(),'sem cartao: orienta o usuario')
def espera():
    t=time.time()
    while app.lendo and time.time()-t<30: root.update(); time.sleep(.01)
    root.update()
t=time.time(); app.ler(card); app.ler(card); espera(); print('   ',round(time.time()-t,2),'s |',app.resumo.get())
got={j.nome:(j.situacao,j.motivo) for j in app.jogos}
ok(got==esp,f'{len(got)} jogos classificados como esperado'); [print('     ',k,got.get(k),esp.get(k)) for k in set(got)|set(esp) if got.get(k)!=esp.get(k)]
root.lift(); root.update(); time.sleep(.3); root.update(); ImageGrab.grab(window=root.winfo_id()).save(here/'todos.png')
app.filtro.set('nao'); app.mostrar(); ok(len(app.tabela.get_children())==sum(v[0]=='nao' for v in esp.values()),'filtro Nao da')
app.busca.set('aventura 01'); root.update(); ok(len(app.tabela.get_children())==12,'busca')
ImageGrab.grab(window=root.winfo_id()).save(here/'filtro.png')
app.busca.set(''); app.filtro.set('todos'); app.ordenar('situacao'); ok(app.visiveis()[0].situacao=='sim','ordena'); app.ordenar('situacao'); ok(app.visiveis()[-1].situacao=='sim','ordena ao contrario')
c.salvar_csv(here/'l.csv',app.visiveis()); ok(len(list(csv.reader(open(here/'l.csv',encoding='utf-8-sig'),delimiter=';')))==len(esp)+1,'csv')
app.ler(here/'nao_existe'); espera(); ok('ainda está' in app.resumo.get(),'pasta que sumiu: '+app.resumo.get()+' '+app.aviso.get()[:50])
import builtins
def ruim(p,*k,**w):
    if str(p).lower().endswith('.sms') and '00' in str(p): raise OSError('x')
    return builtins.open(p,*k,**w)
c.open=ruim; app.ler(card); espera(); ok('não puderam ser lidos' in app.aviso.get(),'avisa sobre arquivos ilegiveis')
ok(ass()==antes,'cartao continua identico'); ok(not erros,'sem erros na janela '+str(erros[:1])); root.destroy(); print('falhas',falhas)
