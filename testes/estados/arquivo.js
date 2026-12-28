// monta ESTADOS.DAT: um setor com as chaves de 128 jogos, os 128 setores deles, e assim por diante
const B=require('./base.js');
const soma=b=>{let h=0;for(const c of b)h=(((h<<1)|(h>>15))&0xffff)^c;return h};
const chave=r=>[soma(r.subarray(0,0x200)),r.length>=0x8000?soma(r.subarray(0x7e00,0x8000)):0];
const setor=f=>{const o=[0,64,...B.ficha(f)];if(o.length-2>250)throw Error('perfil grande');o[0]=o.length;for(const [a0,c0] of f.rem){let a=a0,c=[...c0];while(c.length){const n=Math.min(c.length,127,512-(a&511));o.push(n|((a&256)?128:0),a>>9,a&255,...c.slice(0,n));if((a>>9)+1>o[1])o[1]=(a>>9)+1;if((a>>9)>254)throw Error('remendo longe demais');a+=n;c=c.slice(n)}}o.push(0);if(o.length>512)throw Error('ficha grande '+o.length);return Buffer.concat([Buffer.from(o),Buffer.alloc(512-o.length)])};
// lista: [{k:[a,b],f}]
const arquivo=l=>{const p=[];for(let i=0;i<l.length;i+=128){const q=l.slice(i,i+128),x=Buffer.alloc(512,255);q.forEach((e,j)=>{x.writeUInt16LE(e.k[0],j*4);x.writeUInt16LE(e.k[1],j*4+2)});p.push(x,...q.map(e=>setor(e.f)));}return Buffer.concat(p)};
module.exports={soma,chave,setor,arquivo};
