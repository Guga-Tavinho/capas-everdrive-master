const CY=require(__dirname+'/../sd/cyc.js');
const fs=require('fs'),mk=require(__dirname+'/../emu/z80');const L=JSON.parse(fs.readFileSync(__dirname+'/../sd/lista_m.json'));const [w,W]=[+process.argv[2],+process.argv[3]];
const FR=5000;const OS=fs.readFileSync(__dirname+'/../novo.SMS');const BK=Buffer.alloc(0x4000);{const a=OS.indexOf(Buffer.from('3d3d3de5d5c54f','hex')),b=OS.indexOf(Buffer.from('e3f57cd641fe3f','hex'));if(a<0||b<a)throw 1;OS.copy(BK,0,a,b);OS.copy(BK,0x7fec-0x4000,b,b+20)}
function mach(rom,g){const ram=Buffer.alloc(0x2000),sram=Buffer.alloc(0x8000),nb=Math.max(1,Math.ceil(rom.length/0x4000));const cdm=rom.length>=0x8000&&((rom.readUInt16LE(0x7fe6)+rom.readUInt16LE(0x7fe8))&0xffff)==0&&rom.readUInt16LE(0x7fe6)!=0;
 const m={joy:255,frame:0,ins:0,irqs:0,hook:0,swapped:0,data:0,nmi:0,vram:Buffer.alloc(0x4000),regs:Buffer.alloc(16),cram:Buffer.alloc(32),oob:0};let b=cdm?[0,1,0]:[0,1,2],sr=0,first=true,lat=0,va=0,vc=0,rb=0,vb=0,li=0,lc=255;
 const pos=g.pos,end=g.pos+g.hook.length/2,hk=Buffer.from(g.hook,'hex');
 const phys=a=>a<0x400&&!cdm?a:((b[a>>14]%nb)*0x4000+(a&0x3fff));
 const rd=a=>{if(a>=0xc000){if(m.onrd)m.onrd(a&0x1fff);return ram[a&0x1fff]}if(a>=0x8000&&(sr&8))return sram[(sr&4?0x4000:0)+(a&0x3fff)];if(b[a>>14]==63&&!cdm&&nb<64)return BK[a&0x3fff];const p=phys(a);if(m.onrr)m.onrr(p);return p<rom.length?rom[p]:255};
 const fe=a=>{if(a>=0xc000)return ram[a&0x1fff];if(a>=0x8000&&(sr&8))return sram[(sr&4?0x4000:0)+(a&0x3fff)];if(b[a>>14]==63&&!cdm&&nb<64)return BK[a&0x3fff];const p=phys(a);return p<rom.length?rom[p]:255};
 const wr=(a,v)=>{if(a>=0xc000){if(m.onwr)m.onwr(a&0x1fff,v);ram[a&0x1fff]=v;if(!cdm){if(a>=0xfffd)b[a-0xfffd]=v;else if(a==0xfffc)sr=v}return}if(cdm&&(a==0||a==0x4000||a==0x8000)){b[a>>14]=v&63;return}if(a>=0x8000&&(sr&8))sram[(sr&4?0x4000:0)+(a&0x3fff)]=v};
 const z=mk({rd,fetch:fe,wr,in:p=>{if(p>=0xc0)return p&1?255:m.joy;if(p>=0x80){first=true;if(p&1){const v=vb?0x80:0;vb=0;li=0;return v}const v=rb;rb=m.vram[va++&0x3fff];return v}if(p>=0x40){const l=m.line;return p&1?Math.floor((228-m.left)/228*171)&255:l>218?l-6:l}return 255},
  out:(p,v)=>{if(p<0x80||p>=0xc0)return;if(p&1){if(m.onctl)m.onctl(first,v);if(first){va=va&0x3f00|v;lat=v}else{vc=v>>6;va=(v&63)<<8|lat;if(vc==2){m.regs[v&15]=lat;if(m.onreg)m.onreg(v&15,lat)}if(vc==0)rb=m.vram[va++&0x3fff]}first=!first}else{first=true;if(m.ondat)m.ondat(vc,va&0x3fff,v);if(vc==3){m.cram[va&31]=v;if(m.oncram)m.oncram(va&31,v)}else m.vram[va&0x3fff]=v;rb=v;va++}}});
 m.phys=phys;m.cdm=cdm;m.bk=()=>b.join()+'/'+sr;m.z=z;m.ram=ram;z.sp=0xdff0;const R=m.regs;m.rd=fe;
 m.line=0;m.left=228;m.tot=0;
 m.go=n=>{const t=m.frame+n;while(m.frame<t&&!m.volta&&!m.para){
   while(m.left<=0){m.left+=228;if(++m.line==262)m.line=0;const l=m.line;if(l<=192){if(--lc<0){lc=R[10];li=1}}else lc=R[10];if(l==193){vb=1;m.frame++}}
   if(((vb&&(R[1]&32))||(li&&(R[0]&16)))&&z.irq()){m.irqs++;m.left-=13;if(m.want&&m.line>=192){m.want=0;m.para=1;break}}
   if(z.halt){m.left-=4;continue}
   const pc=z.pc;if(m.vig)m.vig(pc);if(pc==0&&m.tot0)m.volta=m.frame;if(pc==pos&&m.chk){if(fe(pos)==hk[0]&&fe(pos+1)==hk[1]&&fe(pos+5)==hk[5])m.hook++;else m.swapped++}else if(pc==0x66)m.nmi++;
   z.step();m.left-=CY(fe,pc,z.pc)}};

 m.get=()=>({b:[...b],sr,first,lat,va,vc,rb,vb,li,lc,line:m.line,left:m.left,frame:m.frame,irqs:m.irqs,ram:Buffer.from(ram),sram:Buffer.from(sram),vram:Buffer.from(m.vram),regs:Buffer.from(m.regs),cram:Buffer.from(m.cram),z:Object.fromEntries(Object.entries(z).filter(([k,v])=>typeof v!='function').map(([k,v])=>[k,Array.isArray(v)?[...v]:v]))});
 m.set=s=>{b=[...s.b];({sr,first,lat,va,vc,rb,vb,li,lc}=s);m.line=s.line;m.left=s.left;m.frame=s.frame;m.irqs=s.irqs;s.ram.copy(ram);s.sram.copy(sram);s.vram.copy(m.vram);s.regs.copy(m.regs);s.cram.copy(m.cram);for(const k in s.z)z[k]=Array.isArray(s.z[k])?[...s.z[k]]:s.z[k]};
 m.irq=lim=>{m.para=0;m.want=1;const f=m.frame;m.go(lim);const ok=m.para;m.para=0;m.want=0;return !!ok};
 return m}
const press=(m,k,n)=>{m.joy=255&~k;m.go(n);m.joy=255};
const abre=m=>{m.go(150);for(let i=0;i<5;i++){press(m,16,6);m.go(60);if(i&1)press(m,8,20)}};


module.exports={L,mach,press,abre,w,W,fs};