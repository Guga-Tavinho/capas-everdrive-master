import sys,json,hashlib,pickle; from pathlib import Path
sys.path.insert(0,sys.argv[1]); import edms_pause_checker as c, pause_patch as pp
d=Path(sys.argv[2]); (d/'roms').mkdir(exist_ok=True); out={}; tot=0
for r in c.listar_roms(Path('H:/'))[0]:
    if r.suffix.lower()=='.gg' or r.stat().st_size>0x100000: continue
    b=r.read_bytes(); h=hashlib.sha1(b).hexdigest()[:16]
    if h in out: out[h]['n']+=1; continue
    pos,m=pp.analisar(b[:pp.TAM_LEITURA],len(b)); base=pp.cabecalho(len(b)); s=b[base:]; (d/'roms'/h).write_bytes(s)
    hk=(pp.escolher_hook(s)+pp.inicio_interrupcao(s[:256])).hex() if pos else ''
    out[h]=dict(id=h,nome=r.name,ext=r.suffix.lower(),pos=pos or 0,hook=hk,motivo=m or '',n=1); tot+=len(b)
json.dump(list(out.values()),open(d/'lista.json','w')); print(len(out),'roms diferentes',tot>>20,'MB', sum(bool(x['pos']) for x in out.values()),'aceitas')
