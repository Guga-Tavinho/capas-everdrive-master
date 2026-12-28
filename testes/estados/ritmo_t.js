// ritmo do jogo parado nos primeiros 1500 quadros: original, versao sem cheats e com todos os que cabem. uso: w W [regex]
const C=require('./cheats_t.js');const {B,ed}=C;const fs=B.fs;const [,,w,W,re]=process.argv;
const J=B.L.filter(g=>(!re||new RegExp(re).test(g.nome))&&C.setor(C.cab(fs.readFileSync('../sd/roms/'+g.id)))).sort((a,b)=>a.id<b.id?-1:1);
for(let q=+w;q<J.length;q+=+W){const g=J[q];try{const rom=fs.readFileSync('../sd/roms/'+g.id),R=C.cab(rom),s=C.setor(R),I=C.itens(s),lim=s[1];
 const {m,play}=C.liga(rom);play(m);const base=Buffer.from(m.flash.subarray(ed.GAME,ed.GAME+0x100000));
 const y=C.liga(rom).m;C.abreCheats(y);let t=0,at=0;const lig=[];I.forEach((c,i)=>{if(t+c.ram.length<=lim){t+=c.ram.length;at=C.marca(y,[i],at);lig.push(i)}});C.sai(y);const F=C.joga(y);
 const o=Buffer.alloc(0x100000,255);R.copy(o);const res=[];
 for(const f of [o,base,F]){const k=B.novo(f);const v=[];let sem=0,ls=0;for(let b=0;b<25;b++){const i0=k.irqs;for(let n=0;n<60;n++){const a=k.irqs;k.go(1);if(k.irqs==a)sem++;if(k.irqs-a>3)ls++}v.push(Math.round((k.irqs-i0)/6)/10)}res.push({v,sem,ls})}
 const [a,b,c]=res;const dif=(x,y)=>x.v.filter((z,i)=>Math.abs(z-y.v[i])>.3).length;const d1=dif(a,b),d2=dif(b,c);
 console.log((d1>2||d2>2?'** ':'   ')+g.nome.slice(0,52).padEnd(52),'cod',t,'| quadros com linha',a.ls,b.ls,c.ls,'| sem irq',a.sem,b.sem,c.sem,'| dif orig/v10',d1,'v10/cheat',d2);if(d1>2||d2>2)for(const r of res)console.log('      ',r.v.join(' '))
}catch(e){console.log('ERRO',g.nome,String(e.stack).slice(0,200))}}
