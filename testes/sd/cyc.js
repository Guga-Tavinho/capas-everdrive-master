const B=[4,10,7,6,4,4,7,4,4,11,7,6,4,4,7,4, 8,10,7,6,4,4,7,4,12,11,7,6,4,4,7,4, 7,10,16,6,4,4,7,4,7,11,16,6,4,4,7,4, 7,10,13,6,11,11,10,4,7,11,13,6,4,4,7,4];
for(let o=0x40;o<0xc0;o++)B[o]=(o&7)==6||(o>=0x70&&o<0x78)?7:4;B[0x76]=4;
B.push(5,10,10,10,10,11,7,11,5,10,10,8,10,17,7,11, 5,10,10,11,10,11,7,11,5,4,10,11,10,4,7,11, 5,10,10,19,10,11,7,11,5,4,10,4,10,8,7,11, 5,10,10,4,10,11,7,11,5,6,10,4,10,4,7,11);
const hl=o=>(o>=0x40&&o<0xc0&&o!=0x76&&((o&7)==6||(o>=0x70&&o<0x78)));
// ciclos da instrucao em pc; np = pc depois de executar
module.exports=(rd,pc,np)=>{const o=rd(pc),n=k=>rd(pc+k&0xffff),d=(np-pc)&0xffff;
 if(o==0xcb){const x=n(1);return (x&7)==6?((x>>6)==1?12:15):8}
 if(o==0xed){const x=n(1);if(x>=0xa0&&x<0xc0)return d==0?21:16;if(x<0x40||x>=0x80)return 8;const l=x&7;return l<2?12:l==2?15:l==3?20:l==5?14:l==7?(x>=0x60&&x<0x70?18:x<0x60?9:8):8}
 if(o==0xdd||o==0xfd){const x=n(1);if(x==0xcb)return (n(3)>>6)==1?20:23;if(x==0x34||x==0x35)return 23;if(x==0x36||hl(x))return 19;return B[x]+4}
 let t=B[o];
 if((o&0xe7)==0x20||o==0x10){if(d!=2)t+=5}else if((o&0xc7)==0xc0){if(d!=1)t+=6}else if((o&0xc7)==0xc4){if(d!=3)t+=7}
 return t};
