// a firmware poe o pause no mesmo lugar que tools/pause_patch.py (a regra do EDMS-Pause) em todos os jogos da lista?
// uso: node confere_pause.js w W <saida.json>
const B=require('./base.js');const {fs}=B;const G=require('./grava5.js');const [,,w,W,saida]=process.argv;const out=[];
for(let n=+w;n<B.L.length;n+=+W){const g=B.L[n],r=fs.readFileSync('../sd/roms/'+g.id),o={nome:g.nome,menu:g.menu,motivo:g.motivo};try{
 const J=G('../novo.SMS',r,null,{ext:g.ext.slice(1).toUpperCase()}).jogo;const e=Buffer.from(r);
 if(!g.motivo){const h=Buffer.from(g.menu?g.hook.replace('f5dbdce631','f5dbdce630'):g.hook,'hex');e[0x38]=0xc3;e.writeUInt16LE(g.pos,0x39);h.copy(e,g.pos)}
 const d=[];for(let i=0;i<r.length&&i<0xfc000;i++)if(J[i]!=e[i])d.push(i);o.dif=d.length;o.onde=d.slice(0,8).map(x=>x.toString(16)).join();o.banco=J.subarray(0xfc000,0xfc003).toString('hex')=='3d3d3d'}catch(x){o.erro=String(x.stack).slice(0,200)}out.push(o)}
fs.writeFileSync(saida,JSON.stringify(out));
