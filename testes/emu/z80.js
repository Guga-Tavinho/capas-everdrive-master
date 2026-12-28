// Z80 (sem flags nao documentadas). bus: rd,wr,in,out,fetch
module.exports=function(bus){
const S=128,Z=64,H=16,P=4,N=2,C=1;
const c={a:0,f:0,b:0,c:0,d:0,e:0,h:0,l:0,ix:0,iy:0,sp:0,pc:0,iff1:0,iff2:0,im:0,halt:0,ei:0,alt:[0,0,0,0,0,0,0,0]};
const par=v=>{v^=v>>4;v^=v>>2;v^=v>>1;return (v&1)?0:P};
const f8=()=>{const v=bus.fetch(c.pc);c.pc=(c.pc+1)&0xffff;return v};
const f16=()=>{const l=f8();return l|f8()<<8};
const sg=v=>v<128?v:v-256;
const push=v=>{c.sp=(c.sp-1)&0xffff;bus.wr(c.sp,v>>8);c.sp=(c.sp-1)&0xffff;bus.wr(c.sp,v&255)};
const pop=()=>{const l=bus.rd(c.sp);c.sp=(c.sp+1)&0xffff;const h=bus.rd(c.sp);c.sp=(c.sp+1)&0xffff;return l|h<<8};
let I='';// '', 'ix','iy'
const hl=()=>I?c[I]:c.h<<8|c.l, shl=v=>{v&=0xffff;if(I)c[I]=v;else{c.h=v>>8;c.l=v&255}};
const rp=i=>i==0?c.b<<8|c.c:i==1?c.d<<8|c.e:i==2?hl():c.sp;
const srp=(i,v)=>{v&=0xffff;if(i==0){c.b=v>>8;c.c=v&255}else if(i==1){c.d=v>>8;c.e=v&255}else if(i==2)shl(v);else c.sp=v};
const R=['b','c','d','e','h','l','','a'];
let ea=-1;const addr=()=>{if(!I)return c.h<<8|c.l;if(ea<0)ea=(c[I]+sg(f8()))&0xffff;return ea};
const g=(i,mem)=>{if(i==6)return bus.rd(addr());if(I&&!mem&&(i==4||i==5))return i==4?c[I]>>8:c[I]&255;return c[R[i]]};
const s=(i,v,mem)=>{v&=255;if(i==6)bus.wr(addr(),v);else if(I&&!mem&&(i==4||i==5))c[I]=i==4?(c[I]&255)|v<<8:(c[I]&0xff00)|v;else c[R[i]]=v};
const alu=(o,v)=>{const a=c.a;let r,cy=c.f&C;switch(o){
case 0:case 1:cy=o?cy:0;r=a+v+cy;c.f=(r&S)|((r&255)?0:Z)|((a^v^r)&H)|(((a^r)&(v^r)&128)?P:0)|(r>255?C:0);c.a=r&255;break;
case 2:case 3:case 7:cy=o==3?cy:0;r=a-v-cy;c.f=(r&S)|((r&255)?0:Z)|((a^v^r)&H)|(((a^v)&(a^r)&128)?P:0)|N|(r<0?C:0);if(o!=7)c.a=r&255;break;
case 4:c.a=a&v;c.f=(c.a&S)|(c.a?0:Z)|H|par(c.a);break;
case 5:c.a=a^v;c.f=(c.a&S)|(c.a?0:Z)|par(c.a);break;
case 6:c.a=a|v;c.f=(c.a&S)|(c.a?0:Z)|par(c.a);break;}};
const cc=i=>{const t=[Z,C,P,S][i>>1];return !!(c.f&t)==!!(i&1)};
const inc=v=>{const r=(v+1)&255;c.f=(c.f&C)|(r&S)|(r?0:Z)|((v&15)==15?H:0)|(v==127?P:0);return r};
const dec=v=>{const r=(v-1)&255;c.f=(c.f&C)|(r&S)|(r?0:Z)|((v&15)==0?H:0)|(v==128?P:0)|N;return r};
const rot=(o,v)=>{let k,r;switch(o){case 0:k=v>>7;r=v<<1|k;break;case 1:k=v&1;r=v>>1|k<<7;break;case 2:k=v>>7;r=v<<1|(c.f&C);break;case 3:k=v&1;r=v>>1|(c.f&C)<<7;break;case 4:k=v>>7;r=v<<1;break;case 5:k=v&1;r=v>>1|v&128;break;case 6:k=v>>7;r=v<<1|1;break;case 7:k=v&1;r=v>>1;break}r&=255;c.f=(r&S)|(r?0:Z)|par(r)|k;return r};
function cb(){if(I)addr();const o=f8(),y=o>>3&7,z=o&7,x=o>>6;const zz=I?6:z;const v=g(zz,1);
 if(x==1){c.f=(c.f&C)|H|((v>>y&1)?0:Z|P);return}
 const r=x==0?rot(y,v):x==2?v&~(1<<y):v|1<<y;s(zz,r,1)}
function ed(){const o=f8();if(o>=0x40&&o<0x80){const y=o>>3&7,z=o&7,p=y>>1,q=y&1;switch(z){
 case 0:{const v=bus.in(c.c);if(y!=6)s(y,v);c.f=(c.f&C)|(v&S)|(v?0:Z)|par(v);return}
 case 1:bus.out(c.c,y==6?0:g(y));return;
 case 2:{const a=rp(2),b=rp(p),k=c.f&C;let r;if(q){r=a+b+k;c.f=((~(a^b)&(a^r)&0x8000)?P:0)|(r>0xffff?C:0)}else{r=a-b-k;c.f=N|(((a^b)&(a^r)&0x8000)?P:0)|(r<0?C:0)}c.f|=((a^b^r)>>8)&H;r&=0xffff;c.f|=(r>>8&S)|(r?0:Z);srp(2,r);return}
 case 3:{const a=f16();if(q)srp(p,bus.rd(a)|bus.rd(a+1&0xffff)<<8);else{const v=rp(p);bus.wr(a,v&255);bus.wr(a+1&0xffff,v>>8)}return}
 case 4:{const v=c.a;c.a=0;alu(2,v);return}
 case 5:c.pc=pop();c.iff1=c.iff2;return;
 case 6:c.im=[0,0,1,2][y&3];return;
 case 7:if(y==2||y==3){c.r=(c.r||0)*5+77&127;c.a=c.r;c.f=(c.f&C)|(c.a?0:Z)|(c.iff2?P:0);return}if(y<2)return;if(y==4||y==5){const m=rp(2),v=bus.rd(m);if(y==4){bus.wr(m,(v>>4|c.a<<4)&255);c.a=c.a&0xf0|v&15}else{bus.wr(m,(v<<4|c.a&15)&255);c.a=c.a&0xf0|v>>4}c.f=(c.f&C)|(c.a&S)|(c.a?0:Z)|par(c.a);return}}
 }
 const d=(o&8)?-1:1,rep=o&16;
 if((o&0xe7)==0xa0){const v=bus.rd(rp(2));bus.wr(rp(1),v);srp(2,rp(2)+d);srp(1,rp(1)+d);srp(0,rp(0)-1);c.f=c.f&(S|Z|C)|(rp(0)?P:0);if(rep&&rp(0))c.pc=c.pc-2&0xffff;return}
 if((o&0xe7)==0xa1){const k=c.f&C,a=c.a;alu(7,bus.rd(rp(2)));c.a=a;srp(2,rp(2)+d);srp(0,rp(0)-1);c.f=c.f&~(P|C)|k|(rp(0)?P:0);if(rep&&rp(0)&&!(c.f&Z))c.pc=c.pc-2&0xffff;return}
 if((o&0xe7)==0xa3){const v=bus.rd(rp(2));c.b=c.b-1&255;bus.out(c.c,v);srp(2,rp(2)+d);c.f=N|(c.b?0:Z);if(rep&&c.b)c.pc=c.pc-2&0xffff;return}
 if((o&0xe7)==0xa2){const v=bus.in(c.c);bus.wr(rp(2),v);c.b=c.b-1&255;srp(2,rp(2)+d);c.f=N|(c.b?0:Z);if(rep&&c.b)c.pc=c.pc-2&0xffff;return}
 if(o<0x40||o>=0xc0||(o>=0x80&&o<0xa0))return;
 throw Error('ED '+o.toString(16)+' em '+c.pc.toString(16))}
c.step=function(){ea=-1;I='';const ie=c.ei;let o=f8();while(o==0xdd||o==0xfd){I=o==0xdd?'ix':'iy';o=f8()}
 if(o==0xcb)cb();else if(o==0xed){I='';ed()}else{const x=o>>6,y=o>>3&7,z=o&7,p=y>>1,q=y&1;
 if(x==1){if(o==0x76)c.halt=1;else{const m=y==6||z==6;s(y,g(z,m),m)}}
 else if(x==2)alu(y,g(z));
 else if(x==0)switch(z){
 case 0:if(y==0)break;if(y==1){const t=c.a<<8|c.f;c.a=c.alt[0];c.f=c.alt[1];c.alt[0]=t>>8;c.alt[1]=t&255;break}
  {const e=sg(f8());if(y==2){c.b=c.b-1&255;if(c.b)c.pc=c.pc+e&0xffff}else if(y==3||cc(y-4))c.pc=c.pc+e&0xffff}break;
 case 1:if(!q)srp(p,f16());else{const a=hl(),b=rp(p),r=a+b;c.f=c.f&(S|Z|P)|(((a^b^r)>>8)&H)|(r>0xffff?C:0);shl(r)}break;
 case 2:switch(y){case 0:bus.wr(rp(0),c.a);break;case 1:c.a=bus.rd(rp(0));break;case 2:bus.wr(rp(1),c.a);break;case 3:c.a=bus.rd(rp(1));break;
  case 4:{const a=f16();bus.wr(a,hl()&255);bus.wr(a+1&0xffff,hl()>>8);break}case 5:{const a=f16();shl(bus.rd(a)|bus.rd(a+1&0xffff)<<8);break}
  case 6:bus.wr(f16(),c.a);break;case 7:c.a=bus.rd(f16())}break;
 case 3:srp(p,rp(p)+(q?-1:1));break;
 case 4:s(y,inc(g(y)));break;case 5:s(y,dec(g(y)));break;
 case 6:if(y==6)addr();s(y,f8());break;
 case 7:{const a=c.a,k=c.f&C,ke=c.f&(S|Z|P);switch(y){case 0:c.a=(a<<1|a>>7)&255;c.f=ke|a>>7;break;case 1:c.a=(a>>1|a<<7)&255;c.f=ke|a&1;break;case 2:c.a=(a<<1|k)&255;c.f=ke|a>>7;break;case 3:c.a=a>>1|k<<7;c.f=ke|a&1;break;
  case 5:c.a=a^255;c.f|=H|N;break;case 6:c.f=ke|C;break;case 7:c.f=ke|(k?H:C);break;case 4:{let d=0,cy=k;if((c.f&H)||(a&15)>9)d=6;if(k||a>0x99){d|=0x60;cy=C}const n=c.f&N;c.a=(n?a-d:a+d)&255;c.f=(c.a&S)|(c.a?0:Z)|par(c.a)|n|cy|((a^c.a)&H);break}}}}
 else switch(z){
 case 0:if(cc(y))c.pc=pop();break;
 case 1:if(!q){const v=pop();if(p==3){c.a=v>>8;c.f=v&255}else srp(p,v)}else if(p==0)c.pc=pop();else if(p==1){for(const[i,r]of['b','c','d','e','h','l'].entries()){const t=c[r];c[r]=c.alt[i+2];c.alt[i+2]=t}}else if(p==2)c.pc=hl();else c.sp=hl();break;
 case 2:{const a=f16();if(cc(y))c.pc=a;break}
 case 3:switch(y){case 0:c.pc=f16();break;case 2:bus.out(f8(),c.a);break;case 3:c.a=bus.in(f8());break;
  case 4:{const v=bus.rd(c.sp)|bus.rd(c.sp+1&0xffff)<<8,h=hl();bus.wr(c.sp,h&255);bus.wr(c.sp+1&0xffff,h>>8);shl(v);break}
  case 5:{const d=c.d,e=c.e;c.d=c.h;c.e=c.l;c.h=d;c.l=e;break}case 6:c.iff1=c.iff2=0;break;case 7:c.iff1=c.iff2=1;c.ei=2}break;
 case 4:{const a=f16();if(cc(y)){push(c.pc);c.pc=a}break}
 case 5:if(!q)push(p==3?c.a<<8|c.f:rp(p));else{const a=f16();push(c.pc);c.pc=a}break;
 case 6:alu(y,f8());break;case 7:push(c.pc);c.pc=y*8}}
 if(c.ei)c.ei--;};
c.irq=()=>{if(c.iff1&&!c.ei){c.halt=0;c.iff1=c.iff2=0;push(c.pc);c.pc=0x38;return true}return false};
c.nmi=()=>{c.halt=0;c.iff1=0;push(c.pc);c.pc=0x66};
return c};
