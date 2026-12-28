import sys,json;sys.path.insert(0,sys.argv[1]);import pause_patch as p
S=sys.argv[2];out=[]
for g in json.load(open(S+'/lista.json')):
    R=open(S+'/roms/'+g['id'],'rb').read();c=p.cabecalho(len(R));pos,m=p.analisar(R[:p.TAM_LEITURA],len(R));s=R[c:][:0x8000];g=dict(g,motivo=m or '',menu=0,pos=0,hook='',gela=False)
    if pos:
        r=p.montar_menu(s,len(R)-c);g['menu']=int(bool(r));pos,h=r or p.montar(s);g['pos']=pos;g['hook']=h.hex()
        o=p.montar(s);g['velho']=[o[0],o[1].hex()] if o else None;g['org']=len(p.inicio_interrupcao(s))
        g['gela']=h.startswith(p.GELA) or (bool(r) and (s[0x66]==0xed or (pos<0x4000 and h[17] in(0,2))))
    out.append(g)
json.dump(out,open(S+'/lista_m.json','w'));print(len(out),sum(1 for g in out if g['pos']),'menu',sum(g['menu'] for g in out),'gela',sum(g['gela'] for g in out))
