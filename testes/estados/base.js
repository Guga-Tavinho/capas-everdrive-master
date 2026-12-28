// base comum: monta a flash do jogo como a firmware faz, joga, salva e carrega
const fs=require('fs');const N=require('./nucleo.js');const {L,mach,press}=N;
const B63=f=>fs.readFileSync(__dirname+'/banco63_'+{v5:'v4',w5:'v5'}[f]+'.bin');
const img=(g,ver='v5')=>{
 const r=fs.readFileSync(__dirname+'/../sd/roms/'+g.id),o=Buffer.alloc(0x100000,255);r.copy(o);B63(ver).copy(o,0xfc000);o[0x38]=0xc3;o.writeUInt16LE(g.pos,0x39);Buffer.from(g.hook.replace('f5dbdce631','f5dbdce630'),'hex').copy(o,g.pos);return o};
const no=m=>+m.bk().split(/[,/]/)[1]==63;
const rnd=s0=>{let s=77+s0*7919;return ()=>(s=(s*1103515245+12345)&0x7fffffff)>>16};
const combo=(m,k)=>{m.joy=255&~k;m.go(8);if(!no(m)){m.joy=255;return 'sem hook'}let t=0;while(t++<30&&no(m))m.go(1);m.go(170);m.joy=255;m.vig=()=>{if(!no(m)&&m.z.pc<0xc000){m.para=1;m.vig=null}};m.go(60);const p=m.para;m.para=0;m.vig=null;return p?'ok':'preso'};
const novo=(rom)=>{const m=mach(rom,{pos:0,hook:'00'});m.tot0=1;if(rom.ficha){const s=m.get();rom.ficha.copy(s.sram,0x4300);m.set(s)}return m};
const joga=(m,r,n)=>{for(let i=0;i<n;i++){press(m,[16,16,32,8,8,8,24,24,2,4,1][r()%11],6+r()%30);m.go(4+r()%20)}};
const abre=m=>{for(let i=0;i<6;i++){press(m,16,6);m.go(60)}};
const hx=b=>Buffer.from(b.map(x=>x&63)).toString('hex');
const cd=(a,b)=>{let c=[];for(let j=0;j<32;j++)if((a[j]&63)!=(b[j]&63))c.push(j);return c.join('.')};
// imagem com a firmware nova: remendos e ficha
const B63n=()=>B63('w5');let b63n;
const ficha=f=>{const l=[0x51,0,f.bg&255,f.bg>>8,f.sp&255,f.sp>>8];const fx=[];for(const [n,a] of f.regs){const v=(n&0xc0)==0xc0&&f.fixo?f.fixo[n&15]:undefined;if(v!==undefined&&(v||(n&15))){fx.push([l.length+1,v]);l.push(0x80|n&15,0,0)}l.push(n,a&255,a>>8)}l.push(0);l[1]=l.length;if(f.meio&&(f.sig&255))for(const [a,n] of f.meio)l.push(f.sig&255,f.sig>>8,a&255,a>>8,n);l.push(0);for(const [p,v] of fx){const e=0x8300+l.length;l[p]=e&255;l[p+1]=e>>8;l.push(v)}return Buffer.from(l)};
const soma=b=>{let h=0;for(const c of b)h=(((h<<1)|(h>>15))&0xffff)^c;return h};
// trechos em que o jogo e interrompido no meio de um envio de video
const faixas=(l,total,irq)=>{if(!l.length||total>irq*.4)return [];const p=[...new Set(l.map(x=>parseInt(x[0],16)).filter(x=>x<0xc000))].sort((a,b)=>a-b);const o=[];let i=0;while(i<p.length){let j=i;while(j+1<p.length&&p[j+1]-p[j]<=24&&p[j+1]-p[i]<=500)j++;o.push([p[i],Math.ceil((p[j]-p[i])/2)]);i=j+1}return o.slice(0,30)};
const img5=(g,f)=>{const o=Buffer.from(img(g));(b63n=b63n||Buffer.from(B63n())).copy(o,0xfc000);if(f){for(const [a,c] of f.rem)Buffer.from(c).copy(o,a);f.sig=soma(o.subarray(0x200,0x400));o.ficha=ficha(f)}return o};
module.exports={faixas,soma,img5,ficha,fs,L,mach,press,img,no,rnd,combo,novo,joga,abre,hx,cd};
