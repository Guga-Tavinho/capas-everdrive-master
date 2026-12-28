// EverDrive MS + SMS + cartao SD, o suficiente para rodar a firmware
const fs=require('fs'),mk=require('../emu/z80');
exports.GAME=0x100000; // CFG bit1 = metade do jogo
exports.sd=function(files,spc){ // FAT32 minimo, raiz no cluster 2
 const spf=8,res=4,data=res+2*spf,img=Buffer.alloc((data+900*spc)*512);
 img[0xd]=spc;img.writeUInt16LE(res,0xe);img.writeUInt32LE(spf,0x24);img.write('FAT32   ',0x52);img.writeUInt32LE(2,0x2c);img[510]=0x55;img[511]=0xaa;
 const fat=(c,v)=>{for(const k of[0,1])img.writeUInt32LE(v,(res+k*spf)*512+c*4)};fat(0,0x0ffffff8);fat(1,0x0fffffff);fat(2,0x0fffffff);
 let next=3,e=data*512;const ent=(n,x,at,cl,sz)=>{img.write(n.padEnd(8)+x.padEnd(3),e,'latin1');img[e+11]=at;img.writeUInt16LE(cl>>16,e+20);img.writeUInt16LE(cl&0xffff,e+26);img.writeUInt32LE(sz,e+28);e+=32};
 for(const f of files){const n=Math.max(1,Math.ceil(f.data.length/512/spc)),cl=next;
  // clusters fora de ordem (fragmentado)
  const list=[...Array(n).keys()].map(i=>cl+i);if(n>5)[list[2],list[4]]=[list[4],list[2]];
  list.forEach((c,i)=>{fat(c,i+1<n?list[i+1]:0x0fffffff);f.data.copy(img,(data+(c-2)*spc)*512,i*spc*512,Math.min(f.data.length,(i+1)*spc*512))});
  if(f.lfn){const u=[...f.lfn].map(c=>c.charCodeAt(0));u.push(0);while(u.length%13)u.push(0xffff);let ck=0;for(const ch of Buffer.from(f.name.padEnd(8)+f.ext.padEnd(3)))ck=((ck&1)<<7)+(ck>>1)+ch&255;
   const k=u.length/13;for(let i=k;i>0;i--){img[e]=i|(i==k?0x40:0);img[e+11]=0xf;img[e+13]=ck;const p=u.slice((i-1)*13,i*13);[1,3,5,7,9,14,16,18,20,22,24,28,30].forEach((o,j)=>img.writeUInt16LE(p[j],e+o));e+=32}}
  next+=n;ent(f.name,f.ext,f.dir?0x10:0x20,cl,f.dir?0:f.data.length)}
 return img};
exports.machine=function(os,sd,hdr){
 const flash=Buffer.alloc(0x200000,0xff);os.copy(flash,0x10000);const ram=Buffer.alloc(0x2000),sram=Buffer.alloc(0x8000,0x37);
 const m={flash,ram,sram,joy:0xff,frame:0,vb:0,irqOn:0,ins:0,game:false,prog:0,vram:Buffer.alloc(0x4000)};
 let cfg=0,b=[4,5,2],bc=[0,0,0],busy=0,st='idle',bypass=false,erase=0,togg=0;
 let sq=0;let wl=-1,ws=0,wb=[];m.map=()=>[...b,...bc,cfg];let rx=0xff,q=[],cmd=[],stream=-1,pos=0,va=0,vc=0,first=true;
 const spi=v=>{if(!(cfg&2))return 0xff;
  if(wl>=0){if(ws==0){if(v==0xff&&q.length)return q.shift();if(v==0xfc){ws=1;wb=[]}else if(v==0xfd){wl=-1}return 0xff}
   if(ws==1){wb.push(v);if(wb.length==514){if(!sd.put)throw Error('gravou no cartao');sd.put(wl++,Buffer.from(wb.slice(0,512)));m.gravou=(m.gravou||0)+1;ws=0;q=[0xe5,0,0]}return 0xff}}
  if(cmd.length||(v&0xc0)==0x40){cmd.push(v);if(cmd.length==6){run(cmd);cmd=[]}return 0xff}
  if(q.length)return q.shift();
  if(stream>=0){const n=pos++;if(n<3)return 0xff;if(n==3)return 0xfe;if(n<516)return sd.get(stream)[n-4];if(n==516)return 0xfe;/*crc proposital*/pos=0;stream++;return 0xfe}
  return 0xff};
 const run=x=>{const a=((x[1]<<24|x[2]<<16|x[3]<<8|x[4])>>>0);stream=-1;switch(x[0]&63){
  case 0:q=[0xff,1];break;case 8:q=[0xff,1,0,0,1,0xaa];break;case 55:q=[0xff,1];break;case 41:q=[0xff,0];break;
  case 58:q=[0xff,0,0xc0,0xff,0x80,0];break;case 12:q=[0xff,0];wl=-1;break;case 25:q=[0xff,0];wl=a;ws=0;break;case 18:q=[0xff,0];if(!sd.get(a)){m.fora=a;break}stream=a;pos=0;break;
  default:throw Error('CMD'+(x[0]&63))}};
 const phys=a=>{const s=a>>14;return (((bc[s]&2)?0x100000:0)+((b[s]&63)*0x4000)+(a&0x3fff))};
 const rd=(a,exec)=>{if(a>=0xc000)return ram[a&0x1fff];
  if((cfg&1)&&a>=0x7f00&&a<0x7f04&&!exec){if(a==0x7f00)return rx;if(a==0x7f01){const r=busy>0?64:0;return r}return a==0x7f03?1:0}
  if(a>=0x8000&&(bc[2]&8))return sram[((bc[2]&4)?0x4000:0)+(a&0x3fff)];
  if(busy>0){if(exec)throw Error('executou da flash durante gravacao em '+a.toString(16));if(a>=0x8000&&st=='erasing'){togg^=0x40;return togg}throw Error('leu flash ocupada '+a.toString(16))}
  return flash[phys(a)]};
 const fw=(a,v)=>{if(busy>0&&st!='erasing')throw Error('escreveu na flash ocupada');const l=a&0xfff,pa=phys(a);
  if(st=='erasing'){if(v!=0x30)throw Error('erase');{const z=pa<0x10000?0x2000:0x10000,q=pa-pa%z;flash.fill(0xff,q,q+z);m.er=(m.er||0)+1;m.erb=m.erb||[];m.erb.push(q)}busy=60;return}
  if(st=='prog'){if((flash[pa]&v)!=v)throw Error('gravou sem apagar em '+pa.toString(16));flash[pa]=v;m.prog++;busy=6;st='idle';return}
  if(bypass){if(v==0xa0)st='prog';else if(v==0x90)st='exit';else if(st=='exit'&&v==0){bypass=false;st='idle'}else throw Error('bypass '+v);return}
  if(st=='idle'&&l==0xaaa&&v==0xaa){st='u1';return}if(st=='u1'&&l==0x555&&v==0x55){st='u2';return}
  if(st=='u2'&&l==0xaaa){if(v==0x20){bypass=true;st='idle';return}if(v==0xa0){st='prog';return}if(v==0x80){st='e0';return}}
  if(st=='e0'&&l==0xaaa&&v==0xaa){st='e1';return}if(st=='e1'&&l==0x555&&v==0x55){st='e2';return}
  if(st=='e2'&&v==0x30){st='erasing';fw(a,v);return}throw Error('seq flash '+st+' '+a.toString(16)+' '+v)};
 const wr=(a,v)=>{if(a>=0xc000){ram[a&0x1fff]=v;if(a>=0xfffd){b[a-0xfffd]=v;return}
   if(a==0xfff8&&!m.locked)cfg=v;else if(a==0xfff9){sq=(sq*256+v)>>>0;if(sq==0x0052454e){m.unl=true;m.locked=false}else if(v==0&&m.unl)m.locked=true}else if(a>=0xfffa&&a<=0xfffc&&!m.locked)bc[a-0xfffa]=v;return}
  if((cfg&1)&&a>=0x7f00&&a<0x7f04){if(a==0x7f00)rx=spi(v);return}
  if(a>=0x8000){if(bc[2]&8){sram[((bc[2]&4)?0x4000:0)+(a&0x3fff)]=v;return}if(!(cfg&32)&&(cfg&1))fw(a,v)}};
 const bus={rd:a=>rd(a,false),fetch:a=>rd(a,true),wr,in:p=>{if(p>=0xc0){if(p&1)return 0xff;m.polls=(m.polls||0)+1;return m.joy}
   if(p>=0x80){first=true;if(p&1){const v=(m.vb?0x80:0)|(m.hl?0:0);m.vb=0;m.li=0;return v}const v=rbuf;rbuf=m.vram[va++&0x3fff];return v}
   if(p>=0x40){const l=Math.floor((m.ins%FR)/FR*262+192)%262;return p&1?0:l>218?l-6:l}return 0xff},
  out:(p,v)=>{if(p>=0x40&&p<0x80&&m.psg)m.psg.push(v);if(p<0x80||p>=0xc0)return;if(p&1){if(first){va=va&0x3f00|v;lat=v}else{vc=v>>6;va=(v&63)<<8|lat;if(vc==2)m.regs[v&15]=lat;if(vc==0)rbuf=m.vram[va++&0x3fff]}first=!first}else{first=true;if(vc==3)m.cram[va&31]=v;else m.vram[va&0x3fff]=v;rbuf=v;va++}}};
 let lat=0,rbuf=0,lc=255;m.regs=Buffer.alloc(16);m.cram=Buffer.alloc(32);m.li=0;const FR=5000;
 const z=mk(bus);m.z=z;

 m.run=(n,until)=>{for(let i=0;i<n;i++){if(++m.ins%FR==0){m.vb=1;m.frame++;if(m.onframe)m.onframe()}
   if(busy>0&&--busy==0&&st=='erasing')st='idle';
   if(m.locked&&z.pc==0){m.game=!!(bc[0]&2);if(!m.game)m.volta=(m.volta||0)+1}
   if(m.game){if(m.real){if(m.ins%19==0){const l=Math.floor((m.ins%FR)/19);if(l>70){if(l-71<=192){if(--lc<0){lc=m.regs[10];m.li=1}}}else lc=m.regs[10]}
     if((m.vb&&(m.regs[1]&32))||(m.li&&(m.regs[0]&16)))z.irq()}else if(m.vb)z.irq()}
   if(!z.halt)z.step();
   if(until&&until())return true}return false};
 m.text=()=>{let o='';for(let y=0;y<24;y++){let l='';for(let x=0;x<32;x++){const t=m.vram[0x3800+(y*32+x)*2];l+=t>=32&&t<127?String.fromCharCode(t):' '}o+=l.trimEnd()+'\n'}return o};
 m.png=f=>{const zl=require('zlib'),W=256,HH=192,px=Buffer.alloc(HH*(W*3+1)),V=m.vram,R=m.regs,put=(x,y,c)=>{const v=m.cram[c],o=y*(W*3+1)+1+x*3;px[o]=(v&3)*85;px[o+1]=(v>>2&3)*85;px[o+2]=(v>>4&3)*85};
  if(R[1]&64)for(let y=0;y<HH;y++){const line=[];const nt=(R[2]&14)<<10;for(let x=0;x<W;x++){const sx=(x-(y<16&&(R[0]&64)?0:R[8]))&255,sy=((x>=192&&(R[0]&128))?y:y+R[9])%224,a=nt+((sy>>3)*32+(sx>>3))*2,t=V[a]|V[a+1]<<8;const xx=t&0x200?sx&7:7-(sx&7),yy=t&0x400?7-(sy&7):sy&7,q=((t&511)*32+yy*4)&0x3fff;let c=0;for(let i=0;i<4;i++)c|=(V[q+i]>>xx&1)<<i;line.push([c+((t&0x800)?16:0),(t&0x1000)&&c]);put(x,y,line[x][0])}
   const sa=(R[5]&0x7e)<<7,h=R[1]&2?16:8;const done=[];for(let i=0;i<64;i++){const sy0=V[sa+i];if(sy0==208)break;const yy=y-(sy0>240?sy0-255:sy0+1);if(yy<0||yy>=h)continue;let n=V[sa+129+i*2];if(h==16)n&=254;const X=V[sa+128+i*2]-((R[0]&8)?8:0),q=(((R[6]&4)?0x2000:0)+n*32+yy*4)&0x3fff;for(let j=0;j<8;j++){let c=0;for(let k=0;k<4;k++)c|=(V[q+k]>>(7-j)&1)<<k;const x=X+j;if(c&&x>=0&&x<W&&!done[x]&&!line[x][1]){done[x]=1;put(x,y,16+c)}}}
   if(R[0]&32)for(let x=0;x<8;x++)put(x,y,16+(R[7]&15))}
  const T=[];for(let n=0;n<256;n++){let c=n;for(let k=0;k<8;k++)c=c&1?0xedb88320^c>>>1:c>>>1;T[n]=c>>>0}const crc=b=>{let c=0xffffffff;for(const x of b)c=T[(c^x)&255]^c>>>8;return(c^0xffffffff)>>>0};
  const ch=(t,d)=>{const b=Buffer.concat([Buffer.from(t),d]),o=Buffer.alloc(b.length+8);o.writeUInt32BE(d.length,0);b.copy(o,4);o.writeUInt32BE(crc(b),b.length+4);return o};const ih=Buffer.alloc(13);ih.writeUInt32BE(W,0);ih.writeUInt32BE(HH,4);ih[8]=8;ih[9]=2;
  fs.writeFileSync(f,Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),ch('IHDR',ih),ch('IDAT',zl.deflateSync(px)),ch('IEND',Buffer.alloc(0))]))};
 return m};
