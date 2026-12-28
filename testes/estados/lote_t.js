// uso: node lote_t.js w W saida [regex]   firmware de verdade grava com cheats; depois o jogo roda com cada grupo de cheats
const C=require('./cheats_t.js');const {B,ed}=C;const fs=B.fs;const H=x=>require('crypto').createHash('md5').update(x).digest('hex').slice(0,8);const [,,w,W,saida,re]=process.argv;
const vis={};const J=B.L.filter(g=>{if(re&&!new RegExp(re).test(g.nome))return 0;const r=C.cab(fs.readFileSync('../sd/roms/'+g.id));if(!C.setor(r))return 0;const c=C.chave(r).join();if(vis[c])return 0;return vis[c]=1}).sort((a,b)=>a.id<b.id?-1:1);
const nv=Buffer.from('f5dbdce630200c3afefff53e3f32feffcd','hex');
const monta=(base,R,g,I,lig)=>{const bp=base.readUInt16LE(0x39),hl=g.hook.length/2,F=Buffer.from(base);const ram=Buffer.concat(lig.map(i=>I[i].ram));
 if(ram.length){const n=ram.length;/* o fim do hook fica no mesmo lugar */const org=base.subarray(bp+19,bp+hl);F.hp=0;return null}return F};
// a mesma conta da firmware: grava com a firmware mesmo
const grava=(rom,ext,lig,op={})=>{const {m,play}=C.liga(rom,{ext,...op});if(!lig){play(m);return {F:Buffer.from(m.flash.subarray(ed.GAME,ed.GAME+0x100000)),m}}C.abreCheats(m);const t0=m.text();C.marca(m,lig);const t1=m.text();C.sai(m);return {F:C.joga(m),m,t0,t1}};
const roda=(F,m)=>{const k=B.novo(F);const z=k.get();Buffer.from(m.sram).copy(z.sram);k.set(z);const v=[],h=[];const foto=()=>h.push(H(k.vram)+H(k.cram));for(let b=0;b<15;b++){const i0=k.irqs;k.go(60);v.push((k.irqs-i0)/60);foto()}
 const r=B.rnd(3);for(let b=0;b<6;b++){const i0=k.irqs,f0=k.frame;B.abre(k);B.joga(k,r,6);v.push((k.irqs-i0)/Math.max(1,k.frame-f0));foto()}
 let u=0;for(let i=1;i<h.length;i++)if(h[i]!=h[i-1])u=i;return {v:v.map(x=>+x.toFixed(1)),n:new Set(h).size,u,volta:k.volta||0,tela:!!(k.regs[1]&64),cor:new Set([...k.cram]).size}};
const ruim=(a,b)=>{const o=[];if(b.volta>a.volta)o.push('volta ao inicio '+a.volta+'>'+b.volta);if(b.n<a.n*.6&&b.n<a.n-3)o.push('telas '+a.n+'>'+b.n);if(b.u<a.u-4)o.push('parou em '+b.u+' de '+a.u);const s=x=>x.slice(5,21).reduce((p,q)=>p+q,0)/16;const d=s(b.v)-s(a.v);if(Math.abs(d)>Math.max(.25,s(a.v)*.35))o.push('interrupcoes '+s(a.v).toFixed(1)+'>'+s(b.v).toFixed(1));if(a.tela&&!b.tela)o.push('tela apagada');return o};
module.exports={grava,roda,ruim,J};
if(require.main===module){const out=[];for(let q=+w;q<J.length;q+=+W){const g=J[q],o={id:g.id,nome:g.nome,falhas:[]};const t0=Date.now();try{const rom=fs.readFileSync('../sd/roms/'+g.id),R=C.cab(rom),s=C.setor(R),I=C.itens(s),lim=s[1],ext=g.ext.slice(1).toUpperCase();
 const a=grava(rom,ext);const base=roda(a.F,a.m);o.base=base;
 // grupos: todos os cheats passam por algum
 const falta=new Set(I.map((_,i)=>i)),gs=[];while(falta.size){let t=0;const l=[],end=new Set();for(const i of [...falta]){const es=C.escr(I[i].ram).map(x=>x[0]);if(t+I[i].ram.length<=lim&&!es.some(x=>end.has(x))){l.push(i);t+=I[i].ram.length;es.forEach(x=>end.add(x))}}if(!l.length){o.falhas.push('nao cabe: '+[...falta].map(i=>I[i].nome));break}l.forEach(i=>falta.delete(i));gs.push(l)}
 o.n=I.length;o.grupos=gs.length;
 for(const l of gs){const b=grava(rom,ext,l);if(!I.every(i=>b.t0.includes('[ ] '+i.nome)))o.falhas.push('lista errada\n'+b.t0);if(!I.every((i,x)=>b.t1.includes((l.includes(x)?'[x] ':'[ ] ')+i.nome)))o.falhas.push('marca errada '+l+'\n'+b.t1);
  // flash: remendos, codigo no hook, e mais nada fora da area do hook
  const F=b.F,hp=F.readUInt16LE(0x39),bp=a.F.readUInt16LE(0x39),ram=Buffer.concat(l.map(i=>I[i].ram));const esp=new Map();for(const i of l){const r=I[i].rom;for(let p=0;p<r.length;){const n=r[p]&127,x=r[p+1]*512+(r[p]>>7)*256+r[p+2];for(let y=0;y<n;y++)esp.set(x+y,r[p+3+y]);p+=3+n}}
  if(ram.length&&!F.subarray(hp,hp+0x60).includes(ram))o.falhas.push('codigo fora do hook '+l);for(const [x,y] of esp)if(F[x]!=y)o.falhas.push('remendo '+x.toString(16));
  let d=0;const ini=Math.min(hp,bp),fim=Math.max(hp,bp)+g.hook.length/2+ram.length+2;for(let i=0;i<0x100000;i++)if(F[i]!=a.F[i]&&!esp.has(i)&&!(i>=0x39&&i<0x3b)&&!(i>=ini&&i<fim))d++;if(d)o.falhas.push(d+' bytes a mais mudados');
  const c=roda(F,b.m),x=ruim(base,c);if(x.length){(o.ruins=o.ruins||[]).push({l,nomes:l.map(i=>I[i].nome),x});if(l.length>1)for(const i of l){const e=grava(rom,ext,[i]),y=ruim(base,roda(e.F,e.m));if(y.length)(o.sos=o.sos||[]).push({nome:I[i].nome,ram:I[i].ram.toString('hex'),rom:I[i].rom.toString('hex'),y})}else (o.sos=o.sos||[]).push({nome:I[l[0]].nome,ram:I[l[0]].ram.toString('hex'),rom:I[l[0]].rom.toString('hex'),y:x})}}
 }catch(e){o.falhas.push('ERRO '+String(e.stack).slice(0,400))}o.s=((Date.now()-t0)/1000).toFixed(1);out.push(o);fs.writeFileSync('val3_'+saida+'_'+w+'.json',JSON.stringify(out))}}
