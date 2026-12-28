// save e load de verdade em todos os jogos: a firmware grava, o jogo roda, salva, joga mais, carrega, e o video, as cores
// e a memoria tem de voltar como estavam na hora do save. sem cheats, com cheats, e um carregando o save do outro.
// uso: node estado_t.js w W saida [firmware] [regex]
const [,,w,W,saida,FW='novo.SMS',re='']=process.argv;const fs=require('fs');
const src=fs.readFileSync(__dirname+'/cheats_t.js','utf8').replace("NEW=__dirname+'/../novo.SMS'","NEW=__dirname+'/../"+FW+"'").replace('require.main===module','false');const M=new (require('module'))(__dirname+'/c_x.js',module);M.filename=__dirname+'/c_x.js';M.paths=module.paths;M._compile(src,M.filename);const C=M.exports,{B,ed}=C;
const dif=(a,b,m=255)=>{let n=0;for(let i=0;i<a.length;i++)if((a[i]&m)!=(b[i]&m))n++;return n};
const vis={};const J=B.L.filter(g=>{if(re&&!new RegExp(re).test(g.nome)||vis[g.id])return 0;return vis[g.id]=1}).sort((a,b)=>a.id<b.id?-1:1);
const grava=(rom,ext,l)=>{const {m,play}=C.liga(rom,{ext});if(!l){play(m);return {m,F:Buffer.from(m.flash.subarray(ed.GAME,ed.GAME+0x100000))}}C.abreCheats(m);C.marca(m,l);C.sai(m);return {m,F:C.joga(m)}};
const liga=x=>{const k=B.novo(x.F);const z=k.get();Buffer.from(x.m.sram).copy(z.sram);k.set(z);return k};
const salva=k=>{let t='?';for(let i=0;i<14;i++){let z=k.get();z.sram[0x4400]=0;k.set(z);t=B.combo(k,0x32);if(t=='sem hook'&&i>3)return t;if(t=='ok'&&k.get().sram[0x4400]==0x51)return 'ok';k.go(23)}return t=='ok'?'recusou':t};
const carrega=k=>{let t='?';for(let i=0;i<14&&t!='ok';i++){t=B.combo(k,0x34);if(t!='ok')k.go(23)}return t};
// logo depois do load o jogo ja andou alguns quadros: compara tambem com o jogo que so continuou depois de salvar
const conf=(a,b,k)=>{const i0=k.irqs;k.go(60);return {c:'ok',v:dif(a.vram,b.vram),p:dif(a.cram,b.cram,63),r:dif(a.regs,b.regs),m:dif(a.ram,b.ram),i:k.irqs-i0,volta:k.volta||0}};
if(require.main===module){const out=[];for(let q=+w;q<J.length;q+=+W){const g=J[q],o={id:g.id,nome:g.nome},t0=Date.now();try{const rom=fs.readFileSync('../sd/roms/'+g.id),ext=g.ext.slice(1).toUpperCase();const x=grava(rom,ext);const k=liga(x);k.tot0=1;const r=B.rnd(3);k.go(400);B.abre(k);B.joga(k,r,6);
 const s=salva(k);o.salva=s;if(s=='ok'){const a=k.get();B.joga(k,r,8);k.go(60);const c=carrega(k);o.sem=c=='ok'?conf(a,k.get(),k):{c};
  const st=C.setor(C.cab(rom));if(st&&FW!='v10.SMS'){const I=C.itens(st),l=[];let t=0;I.forEach((i,n)=>{if(t+i.ram.length<=st[1]){t+=i.ram.length;l.push(n)}});o.bytes=t;const y=grava(rom,ext,l),h=liga(y);h.go(400);B.abre(h);B.joga(h,r,5);const passa=(de,para)=>{const z=de.get(),d=para.get();z.sram.copy(d.sram);para.set(d);const c=carrega(para);return c=='ok'?conf(z,para.get(),para):{c}};
   k.volta=0;o.salva2=salva(k);if(o.salva2=='ok')o.semcom=passa(k,h);h.volta=0;o.salva3=salva(h);if(o.salva3=='ok'){o.comsem=passa(h,k);const a=h.get();B.joga(h,r,6);const c=carrega(h);o.com=c=='ok'?conf(a,h.get(),h):{c}}}}
 }catch(e){o.erro=String(e.stack).slice(0,300)}o.s=((Date.now()-t0)/1000).toFixed(1);out.push(o);fs.writeFileSync('est_'+saida+'_'+w+'.json',JSON.stringify(out))}}
