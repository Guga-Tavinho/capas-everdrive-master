// prova de save/load de um jogo: salva em i, carrega estando em j, compara com o jogo que so seguiu em frente
const B=require('./base.js');const {fs}=B;const RG=[0,1,2,3,4,5,6,7,8,9,10];
function provar(g,rom,seg,sem,ext){const r=B.rnd(sem);const fim=Date.now()+seg*1000,meio=Date.now()+seg*330;const pts=[];let m=B.novo(rom);const sg=g.ext!='.sms';
 m.go(120+r()%200);for(let i=0;pts.length<10&&Date.now()<meio;i++){if(m.volta){m=B.novo(rom);m.go(200+r()%200)}const k=r()%6;if(k==0)m.z.nmi();if(k==1)B.press(m,48,8);B.joga(m,r,2+r()%9);if(r()%2)B.abre(m);if(m.volta)continue;m.go(1+r()%7);pts.push(m.get())}
 const o={id:g.id,nome:g.nome,pts:pts.length,n:0,ok:0,cor:0,cor1:0,reg:0,img:0,semhook:0,preso:0,recusou:0,volta:0,ex:[],pal:new Set(pts.map(p=>B.hx(p.cram))).size};if(pts.length<2)return o;
 const am=()=>[2,30,90].map(q=>{m.go(q);return m.get()});
 while(Date.now()<fim&&o.n<24){const i=r()%pts.length;let j=r()%pts.length;if(j==i)j=(j+1)%pts.length;const p=pts[i];m.set(p);m.volta=0;m.sramz&&m.sramz();const s0=m.get();s0.sram[0x4400]=0;m.set(s0);m.go(r()%20);
  let a=B.combo(m,0x32);if(a!='ok'){o[a=='preso'?'preso':'semhook']++;if(o.semhook>12)break;continue}const q=m.get();if(q.sram[0x4400]!=0x51){o.recusou++;continue}
  const vis=new Set();let c0=Buffer.from(m.cram);const rmud=new Set();let r0=Buffer.from(m.regs);const ref=[];for(const w of [2,30,90]){for(let k=0;k<w;k++){m.go(1);for(let x=0;x<32;x++)if(m.cram[x]!=c0[x]){vis.add(x);c0[x]=m.cram[x]}for(const x of RG)if(m.regs[x]!=r0[x]){rmud.add(x);r0[x]=m.regs[x]}}ref.push(m.get())}if(m.volta){m.volta=0;continue}
  const p2={...pts[j],sram:q.sram};m.set(p2);m.volta=0;m.go(1+r()%25);const b=B.combo(m,0x34);if(b!='ok'){o[b=='preso'?'preso':'semhook']++;continue}
  o.n++;const x=am();if(m.volta){o.volta++;o.ex.push('reiniciou '+i+'<'+j);m.volta=0;continue}
  const ce=x.map((y,k)=>{const e=[];if(!sg)for(let c=0;c<32;c++)if((y.cram[c]&63)!=(ref[k].cram[c]&63)&&!vis.has(c))e.push(c);return e});
  const re=x.map((y,k)=>RG.filter(c=>y.regs[c]!=ref[k].regs[c]&&!rmud.has(c)));
  let v=0,v2=0;for(let k=0;k<0x4000;k++){v+=x[0].vram[k]!=ref[0].vram[k];v2+=x[1].vram[k]!=ref[1].vram[k]}
  const diverge=v2>600&&v<40;let bom=1;
  if(ce[1].length&&(ce[2].length||diverge)){o.cor++;bom=0;if(o.ex.length<3)o.ex.push('cor '+i+'<'+j+' q'+pts[i].frame+' '+ce.map(e=>e.join('.')).join('|'))}else if(ce[1].length||ce[0].length)o.cor1++;
  if(re[1].length&&re[0].length&&(re[2].length||diverge)){o.reg++;bom=0;if(o.ex.length<3)o.ex.push('reg '+re.map((e,k)=>e.map(c=>c+':'+ref[k].regs[c].toString(16)+'>'+x[k].regs[c].toString(16)).join(' ')).join('|'))}
  if(v>40){o.img++;bom=0;if(o.ex.length<3)o.ex.push('img '+v+' '+v2)}o.ok+=bom}
 return o}
module.exports={provar};
if(require.main===module){const [,,w,W,seg,sem,saida,filtro,ver]=process.argv;const J=B.L.filter(g=>g.menu&&(!filtro||filtro=='-'||new RegExp(filtro,'i').test(g.nome))).sort((a,b)=>a.id<b.id?-1:1);const out=[];
 const mk=ver?require('./'+ver).imagem:(g=>B.img(g));
 for(let i=+w;i<J.length;i+=+W){let q;try{q=provar(J[i],mk(J[i]),+seg,+sem)}catch(e){q={id:J[i].id,nome:J[i].nome,erro:String(e.stack).slice(0,300)}}out.push(q);fs.writeFileSync('prova/'+saida+'_'+w+'.json',JSON.stringify(out))}}
