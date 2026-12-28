// a firmware de verdade le o arquivo final do cartao e grava cada versao de cada jogo com ficha; compara com a imagem que foi testada
// uso: node e2etudo.js w W <arquivo.dat> <saida>
const B=require('./base.js');const {fs}=B;const G=require('./grava5.js');const [,,w,W,arq,saida]=process.argv;const dat=fs.readFileSync(arq);const {L}=JSON.parse(fs.readFileSync('fichas.json'));
const T=[];for(const e of L)for(const i of e.ids)T.push([e,i]);const out=[];
for(let n=+w;n<T.length;n+=+W){const [e,id]=T[n];const g=B.L.find(x=>x.id==id);const o={id,nome:g.nome};try{let rom=fs.readFileSync('../sd/roms/'+id);const m=G(process.env.FW||'../v5.SMS',rom,dat,{ext:g.ext.slice(1).toUpperCase()});const f=JSON.parse(JSON.stringify(e.f));const esp=B.img5(g,f);let d=0,ex=[];for(let i=0;i<0xf0000;i++)if(m.jogo[i]!=esp[i]&&(i<rom.length||esp[i]!=255)){d++;if(ex.length<6)ex.push(i.toString(16))}
 const fi=B.ficha(f);o.dif=d;o.ex=ex;o.ficha=m.sram.subarray(0x4300,0x4300+fi.length).equals(fi);o.gasto=m.gasto}catch(x){o.erro=String(x.stack).slice(0,200)}out.push(o);fs.writeFileSync('val/'+saida+'_'+w+'.json',JSON.stringify(out))}
