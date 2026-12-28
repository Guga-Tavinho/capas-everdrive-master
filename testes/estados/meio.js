// em que pontos o jogo e interrompido entre o endereco e os dados do video (ali salvar/carregar estraga a imagem)
const B=require('./base.js');const {fs}=B;
function meio(g,quad,sem){const rom=B.img(g);const r=B.rnd(sem),fim=Date.now()+15000;const o={irq:0,meio:0,pcs:{},nmeio:{}};let m,est=0,ret=0,spr=0,pv=-1;
 const liga=()=>{m=B.novo(rom);est=0;m.vig=pc=>{if(pc==0x38&&pv!=0xffff){const sp=m.z.sp;const x=m.ram[sp&0x1fff]|m.ram[sp+1&0x1fff]<<8;if(est!=1){est=1;ret=x;spr=sp;o.irq++}}else if(est==1&&pc==ret&&m.z.sp==(spr+2&0xffff)){est=2}pv=pc};
  m.ondat=()=>{if(est==2){o.meio++;const k=ret.toString(16)+':'+(ret<0xc000?m.phys(ret)>>14:0);o.pcs[k]=(o.pcs[k]||0)+1;est=0}};m.onctl=()=>{if(est==2){est=0}};m.go(60)};liga();let q=60,c=0;
 while(q<quad&&Date.now()<fim){c++;for(let p=0;p<60&&q<quad;p++){m.joy=255&~[16,16,32,8,8,8,24,24,2,4,1,48,18,17][r()%14];const a=6+r()%28,b=3+r()%16;m.go(a);m.joy=255;m.go(b);q+=a+b;if(m.volta){liga();break}}if(c%4==0){liga();m.go(r()%400);q+=200}}
 return {id:g.id,nome:g.nome,ext:g.ext,q,...o,pcs:Object.entries(o.pcs).sort((a,b)=>b[1]-a[1]).slice(0,60)}}
const [,,w,W,quad,sem,saida,filtro]=process.argv;const J=B.L.filter(g=>g.menu&&(!filtro||new RegExp(filtro,'i').test(g.nome))).sort((a,b)=>a.id<b.id?-1:1);const out=[];
for(let i=+w;i<J.length;i+=+W){let q;try{q=meio(J[i],+quad,+sem)}catch(e){q={id:J[i].id,nome:J[i].nome,erro:String(e.stack).slice(0,200)}}out.push(q);fs.writeFileSync('meio/'+saida+'_'+w+'.json',JSON.stringify(out))}
