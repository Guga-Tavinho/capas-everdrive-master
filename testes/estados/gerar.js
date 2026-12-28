// a partir do rastro de um jogo, monta a ficha dele: onde estao as cores e os registradores (T1/T2) ou,
// se o jogo nao guarda, os remendos que fazem ele guardar uma copia em ram que ele nunca usa (T3)
const B=require('./base.js');const {fs}=B;const {LEN}=require('./analisa.js');
const REGN={ed41:0x78,ed49:0x79,ed51:0x7a,ed59:0x7b,ed61:0x7c,ed69:0x7d};// ld a,r
const w16=v=>[v&255,v>>8];
const u8=v=>v&255;

// fichas simples, com o que o jogo ja guarda
function copia(o,q,min){const c=o.copias[q][0];if(c&&c[2]>=min)return c[0];return 0}
function ponteiro(o,q,min){const c=o.pont[q][0];if(c&&c[1]>=min&&c[2]>=2)return c[0]+0x2000;return 0}
function regsRam(o,quais){const l=[],falta=[];for(const k of quais){const r=o.regs[k];if(!r||r.nv<2)continue;const c=r.c[0];if(c&&c[1]>=.97)l.push([k,c[0]]);else falta.push(k)}return {l,falta}}

function simples(o,min=.9){let bg=copia(o,0,min)||ponteiro(o,0,min),sp=copia(o,1,min)||ponteiro(o,1,min);const {l,falta}=regsRam(o,[0,1,2,3,4,5,6,7,8,9,10]);const semcor=o.ext!='.sms'||!Object.values(o.dado).some(s=>s.cor);if(semcor){if(!l.length)return null}else{if(!bg&&!sp)return null;if(!bg&&o.pals[0]>1)return null;if(!sp&&o.pals[1]>1)return null}return {tipo:'copia',bg,sp,regs:l.map(([k,a])=>[0x80|k,a]),falta,rem:[]}}

// remendos
function remendo(o,op={}){const g=B.L.find(x=>x.id==o.id);const rom=B.img(g);const err=s=>({erro:s});
 const ambos=k=>o.baixo[k]&&o.alto[k];const so0=(kk,x)=>kk.split('>').some(k=>ambos(k)&&(x[1]==0||o.baixo[k].op.startsWith('edb3afd3be')));const pares=s=>Object.entries(s.dc||{});const partida=s=>{const p=pares(s);return p.length&&p.every(([kk,x])=>so0(kk,x))};
 const sim=op.sim;// sim: as cores ja tem de onde sair, so faltam os registradores
 const dado=sim?[]:Object.entries(o.dado).filter(([k,s])=>s.cor&&!partida(s)&&!(op.rapido&&s.vid>12*s.cor));const usaA=new Set(dado.flatMap(([k,s])=>pares(s).filter(([kk,x])=>!so0(kk,x)).flatMap(([kk])=>kk.split('>'))));const novoR=dado.some(([k,s])=>s.dc);const baixo=sim?[]:Object.entries(o.baixo).filter(([k])=>!novoR||usaA.has(k));const alto=sim?[]:Object.entries(o.alto).filter(([k])=>!novoR||usaA.has(k));
 const gira=o.maxb>32;
 // registradores que mudam, sem copia na ram e que o jogo nao regrava todo quadro
 const {l:regcop,falta}=regsRam(o,o.ext=='.sms'?[0,1,2,5,6,7,8,9,10]:[0,1,2,3,4,5,6,7]);const quer=falta.filter(k=>{let n=0;for(const p of Object.values(o.regsit[k]||{}))n+=p.n;return n/o.quad<(op.regmax||1.3)||k<2});
 const lowR=new Map(),higR=new Map();const regT=new Set();
 // a tabela que o jogo manda uma vez, ao ligar, nao conta: a copia fica em 0 e o registrador nao e mexido
 const liga=([p,s])=>{const [a,b]=p.split('>');return a==b&&Object.keys(s.v).length==1&&s.n<=4+o.quad*.004};const bC=new Set(baixo.map(x=>x[0])),aC=new Set(alto.map(x=>x[0]));
 for(const k of quer){const P=Object.entries(o.regsit[k]||{}).filter(e=>!liga(e));let bom=P.length>0;for(const [p,s] of P){const [a,b]=p.split('>');if(a==b||a.startsWith('r')||b.startsWith('r')||a=='?')bom=false}
  if(op.semreg||op.comuns&&P.some(([p])=>{const [a,b]=p.split('>');return !bC.has(a)||!aC.has(b)}))bom=false;if(!bom)continue;regT.add(k);for(const [p] of P){const [a,b]=p.split('>');lowR.set(a,1);higR.set(b,1)}}
 if(!dado.length&&!regT.size)return err('nao manda cores');
 const rd=k=>{const [a,b]=k.split(':');const ad=parseInt(a,16),ph=ad<0x400&&!o.cdm?ad:(+b)*0x4000+(ad&0x3fff);return {ad,ph,op:rom.subarray(ph,ph+8).toString('hex')}};
 for(const [k] of [...dado,...baixo])if(k.startsWith('r'))return err('codigo na ram');
 if(baixo.some(([k])=>o.alto[k]))return err('mesma instrucao manda os dois bytes do endereco');
 const altoX=alto.some(([k,s])=>Object.keys(s.vc||{}).some(v=>+v!=0xc0));
 const masc=baixo.some(([k,s])=>Object.keys(s.vc||{}).some(v=>+v>31));
 const vd=dado.reduce((t,[k,s])=>t+s.vid,0);
 const comum=vd>0;// o mesmo codigo manda cores e figuras
 // ram: 32 cores + 2 de trabalho + 11 registradores
 const tam=34+(regT.size?12:0);let S=0,LO=0;
 {// a ram menos citada pelo codigo do jogo, longe das pontas do trecho nunca usado
  const romo=fs.readFileSync(__dirname+'/../sd/roms/'+o.id);const ref=new Uint8Array(0x2000);const cita=new Set([1,0x11,0x21,0x22,0x2a,0x31,0x32,0x3a]),cit2=new Set([0x43,0x4b,0x53,0x5b,0x63,0x6b,0x73,0x7b]);
  for(let p=0;p<romo.length-2;p++)if(romo[p+2]>=0xc0&&(cita.has(romo[p])||(p&&romo[p-1]==0xed&&cit2.has(romo[p])))){const x=(romo[p+1]|romo[p+2]<<8)&0x1fff;if(ref[x]<255)ref[x]++}
  let mel=1e9;for(const [a,n] of o.gaps){if(n<tam+4)continue;for(let p=a+2;p+tam<=a+n-2;p++){if((p&0x1fff)<0x100||(p&0x1fff)+tam>0x1fe0||op.lo0&&(p&255))continue;if((p>>8)!=((p+tam-1)>>8))continue;let c=0;for(let i=-48;i<tam;i++){const x=ref[(p+i)&0x1fff];c+=i<0?Math.min(x,2)*(p+i>=a-16?1:0):Math.min(x,3)*3}const folga=Math.min(p-a,a+n-p-tam,40);const nota=c*4-folga/2+((p&255)?6:0);if(nota<mel){mel=nota;S=p}}}}
 if(!S)return err('sem ram livre');LO=S&255;const HI=S>>8,W=S+32,RL=LO+35;
 // pecas
 const pec={};const cru=LO||masc?S+34:W;
 const low=(t,x)=>{const c=[];if(x.includes('r')&&(cru!=W||!x.includes('c')))c.push(0x32,...w16(cru));if(x.includes('c')){if(masc)c.push(0xe6,0x1f);if(LO)c.push(0xc6,LO);c.push(0x32,...w16(W))}const fl=x.includes('c')&&(masc||LO);if(t=='d3bf')return fl?[0xf5,...c,0xf1,0xd3,0xbf,0xc9]:[...c,0xd3,0xbf,0xc9];if(REGN[t])return [0xf5,REGN[t],...c,0xf1,0xed,parseInt(t.slice(2),16),0xc9];if(t=='ed79')return [0xf5,...c,0xf1,0xed,0x79,0xc9];if(t=='eda3')return [0xf5,0x7e,...c,0xf1,0xed,0xa3,0xc9];return null};
 const hig=(t,cor,reg)=>{let ld;if(t=='d3bf'||t=='ed79')ld=[];else if(REGN[t])ld=[REGN[t]];else if(t=='eda3')ld=[0x7e];else return null;const out=t=='d3bf'?[0xd3,0xbf]:[0xed,parseInt(t.slice(2),16)];let c=[0xf5,...ld];
  if(cor&&comum){if(reg)c.push(0xf5);c.push(...(altoX?[0xfe,0xc0,0x38,2,0x3e,HI]:HI==0xc0?[]:[0xc6,u8(HI-0xc0)]),0x32,...w16(W+1));if(reg)c.push(0xf1)}
  if(reg){const m=[0xc6,RL,0x6f,0x26,HI,0x3a,...w16(cru),0x77];c.push(0xe5,0xd6,0x80,0xfe,11,0x30,m.length,...m,0xe1)}
  return [...c,0xf1,...out,0xc9]};
 const STO=gira?[0xe5,0xf5,0x2a,...w16(W),...(comum?[]:[0x26,HI]),0x77,0x7d,...(LO?[0xd6,LO]:[]),0x3c,0xe6,0x1f,...(LO?[0xc6,LO]:[]),0x32,...w16(W),0xf1,0xe1,0xc9]:[0xe5,0x2a,...w16(W),...(comum?[]:[0x26,HI]),0x77,0x23,0x22,...w16(W),0xe1,0xc9];
 pec.sto={c:STO};let usaSto=false;
 const dat=(t,laco)=>{if(t=='edb3'&&gira)return null;if(t=='eda3'&&laco||t=='edb3'){const cp=[0xe5,0xd5,0xc5,0x48,0x06,0,0xed,0x5b,...w16(W),...(comum?[]:[0x16,HI]),0xed,0xb0,0xed,0x53,...w16(W),0xc1,0xd1,0xe1];const m=t=='edb3'?[0xed,0xb3,0xc9]:[0xed,0xa3,0x20,0xfc,0xc9];return comum?[0xf5,0x3a,...w16(W+1),0xfe,HI,0x20,cp.length,...cp,0xf1,...m]:[0xf5,...cp,0xf1,...m]}
  usaSto=true;if(t=='d3be')return ['sto0'];if(t=='ed79')return [0xcd,'sto',0xed,0x79,0xc9];if(REGN[t])return [0xf5,REGN[t],0xcd,'sto',0xf1,0xed,parseInt(t.slice(2),16),0xc9];if(t=='eda3')return [0xf5,0x7e,0xcd,'sto',0xf1,0xed,0xa3,0xc9];return null};
 // sitios
 const sit=[];const tipos=new Map();const add=(k,papel,extra)=>{const r=rd(k);const t=r.op.slice(0,4);let laco=0,seg=2;
  if(papel=='d'&&t=='eda3'&&!gira){const x=r.op.slice(4);if(x.startsWith('20fc')){laco=1;seg=4}else if(x.startsWith('c2')&&parseInt(x.slice(4,6)+x.slice(2,4),16)==r.ad){laco=1;seg=5}}
  const nome=papel+t+(laco?'L':'')+(extra||'');sit.push({k,...r,t,laco,seg,nome,papel,extra,s:(papel=='d'?o.dado:papel=='l'?o.baixo:o.alto)[k]||{alv:[0]}});if(!tipos.has(nome)){const c=papel=='d'?dat(t,laco):papel=='l'?low(t,extra):hig(t,extra.includes('c'),extra.includes('r'));if(!c)return t;tipos.set(nome,{c,n:0})}tipos.get(nome).n++;return ''};
 // correntes de outi desenrolado
 const cad=new Set();const sd=dado.map(([k,s])=>({k,s,...rd(k)})).sort((a,b)=>a.ph-b.ph);const correntes=[];
 for(let i=0;i<sd.length;){let j=i;while(j+1<sd.length&&sd[j].op.startsWith('eda3eda3')&&sd[j+1].ph==sd[j].ph+2&&sd[j+1].s.cor==sd[i].s.cor&&sd[j+1].s.vid==sd[i].s.vid)j++;if(j-i>=3&&j-i<32&&!gira){correntes.push([sd[i],j-i+1]);for(let k=i;k<=j;k++)cad.add(sd[k].k)}i=j+1}
 let e='';for(const [k] of dado)if(!cad.has(k))e=e||add(k,'d');
 for(const k of new Set([...baixo.map(x=>x[0]),...lowR.keys()]))e=e||add(k,'l',(!sim&&o.baixo[k]?'c':'')+(lowR.has(k)?'r':''));
 const higC=new Set(comum?[...alto.map(x=>x[0]),...dado.flatMap(([k,s])=>Object.keys(s.de||{}))]:[]);if(higC.has('')||[...higC].some(k=>k.startsWith('r')||o.baixo[k]))return err('endereco de figuras de origem desconhecida');for(const k of new Set([...higC,...higR.keys()]))e=e||add(k,'h',(higC.has(k)?'c':'')+(higR.has(k)?'r':''));
 if(e)return err('instrucao nao tratada '+e);
 const porbyte=[...tipos.keys()].filter(n=>n[0]=='d'&&!n.endsWith('L')&&n!='dedb3').length>0;if(comum&&porbyte&&o.cdm)return err('mapper codemasters com codigo comum');
 // lugar livre
 const livre=new Uint8Array(0x10000);for(const a of o.livre0)livre[a]=1;const areas=[];{let i=0;const L0=o.livre0;while(i<L0.length){let j=i;while(j+1<L0.length&&L0[j+1]==L0[j]+1)j++;areas.push([L0[i],j-i+1,0]);i=j+1}}
 for(const [a,n,v,b] of o.livres){if(a<0x66)continue;const fim=((a+n+4)&0x3fff)<16||((a+n)&0x3fff)>=0x3fe0;if(v==255?(n>=12):(n>=(fim?24:op.zeros??96)))areas.push([a+(v?0:4),Math.min(n,400)-(v?0:8),b])}
 {const us=[...dado,...baixo,...alto].map(x=>x[1]);for(const k of [...lowR.keys()])if(o.baixo[k])us.push(o.baixo[k]);const reg=regT.size>0;for(const [sl,cp] of [[1,'m1'],[2,'m2']]){if(areas.some(a=>a[0]>=sl*0x4000&&a[0]<(sl+1)*0x4000))continue;const S1=new Set(us.flatMap(s=>s[cp]||[-1]));if(reg){for(const k of regT)for(const p in o.regsit[k])for(const q of p.split('>')){const x=o.baixo[q]||o.alto[q];if(!x||!x[cp])S1.add(-1)}}if(S1.size==1&&![...S1].includes(-1)){const b=[...S1][0];for(const [a,n,v] of (o.bancos||{})[sl+':'+b]||[]){const fim=((a+n+4)&0x3fff)<16||((a+n)&0x3fff)>=0x3fe0;if(v==255?(n>=12):(n>=(fim?24:op.zeros??96)))areas.push([a+(v?0:4),Math.min(n,400)-(v?0:8),b])}}}}
 const vet=[];for(const [v,n] of o.rst)if(n>=3&&o.livre0.includes(v)&&o.livre0.includes(v+1)&&o.livre0.includes(v+2))vet.push(v);
 // quem ganha vetor: os tipos com mais lugares
 let T=[...tipos.entries()].map(([nome,x])=>({nome,...x})).sort((a,b)=>b.n-a.n);const comV=T.slice(0,vet.length),semV=T.slice(vet.length);
 // sem vetor: call de 3 bytes, levando junto a instrucao seguinte
 const tamI=x=>{const o=x[0];if(o==0xed)return (x[1]&0xc7)==0x43?4:2;if(o==0xdd||o==0xfd){const y=x[1];return y==0xcb?4:1+LEN[y]+(((y&7)==6&&y>=0x40&&y<0xc0)||(y>=0x70&&y<0x78)||(y>=0x34&&y<=0x36)?1:0)}return LEN[o]};
 // algum desvio relativo cai em ad?
 const cai=(s,d)=>{const alvo=s.ph+d,lo=Math.max(0,s.ph-128),hi=s.ph+130;for(let p=lo;p<hi;p++){if(p>=s.ph&&p<s.ph+2)continue;if([0x10,0x18,0x20,0x28,0x30,0x38].includes(rom[p])){const e=rom[p+1];if(p+2+(e<128?e:e-256)==alvo&&![0x10,0x18,0x20,0x28,0x30,0x38,0xd3,0xdb,0x3e,6,14,22,30,38,46].includes(rom[p-1])){let h=0,t=0;for(let q=p-40;q<p-8;q++){if(q<0)continue;let c=q;while(c<p)c+=tamI(rom.subarray(c,c+4));t++;if(c==p)h++}if(h*2>t)return true}}}return false};
 const phsit=new Map(sit.map(s=>[s.ph,s]));const feito=new Set();
 for(const t of semV)for(const s of sit.filter(x=>x.nome==t.nome)){if(s.mod=='nada')continue;if(s.seg>2){s.mod='call';continue}
   const x=[...rom.subarray(s.ph+2,s.ph+8)];const o1=x[0];if(o1==0xc9){s.mod='jp';continue}
   if(phsit.has(s.ph+2)&&!s.junto){const s2=phsit.get(s.ph+2);// dois envios colados: um desvio so para os dois
     if(cai(s,2))return err('sem vetor e com desvio para depois do envio');s.mod='emb';s.seg=2+s2.seg;s.par=s2;s2.mod='nada';s2.junto=1;continue}
   if(s.mod=='nada')continue;
   const L=tamI(x);if(cai(s,2)||(L==1&&0))return err('sem vetor e com desvio para depois do envio');
   s.mod='emb';s.seg=2+L;const volta=s.ad+2+L,rel=e=>s.ad+4+(e<128?e:e-256);
   if(o1==0x10)s.fim=[0x10,3,0xc3,...w16(volta),0xc3,...w16(rel(x[1]))];else if(o1==0x18)s.fim=[0xc3,...w16(rel(x[1]))];else if([0x20,0x28,0x30,0x38].includes(o1))s.fim=[{0x20:0xc2,0x28:0xca,0x30:0xd2,0x38:0xda}[o1],...w16(rel(x[1])),0xc3,...w16(volta)];else if(o1==0xc3||o1==0xe9)s.fim=x.slice(0,L);else if(L==1&&o1==0)s.fim=[0xc3,...w16(volta)];else s.fim=[...x.slice(0,L),0xc3,...w16(volta)];if((o1&0xc7)==0xc7)s.fim=[...x.slice(0,L),0xc3,...w16(volta)]}
 // monta: blocos {nome,c,vetor?}
 const blocos=[];for(const t of comV)blocos.push({nome:t.nome,c:t.c,v:1});for(const t of semV)blocos.push({nome:t.nome,c:t.c});
 for(const [i,[s,n]] of correntes.entries())blocos.push({nome:'cad'+i,c:(()=>{const cp=[0xe5,0xd5,0xc5,0x01,n,0,0xed,0x5b,...w16(W),...(comum?[]:[0x16,HI]),0xed,0xb0,0xed,0x53,...w16(W),0xc1,0xd1,0xe1];return [0xf5,...(comum?[0x3a,...w16(W+1),0xfe,HI,0x20,cp.length]:[]),...cp,0xf1,0xed,0xa3,0xed,0xa3,0xc3,...w16(s.ad+4)]})()});
 for(const s of sit)if(s.mod=='emb'){s.alvo='e'+s.k;blocos.push({nome:s.alvo,c:s.par?[0xcd,'p:'+s.nome,0xcd,'p:'+s.par.nome,0xc3,...w16(s.ad+s.seg)]:[0xcd,'p:'+s.nome,...s.fim]})}
 // d3be = out + sto juntos; senao sto sozinho
 const jun=blocos.find(b=>b.c[0]=='sto0');if(jun)jun.c=[0xd3,0xbe,...STO];else if(usaSto)blocos.push({nome:'sto',c:STO});
 const tamc=c=>c.reduce((t,x)=>t+(typeof x=='string'?2:1),0);
 // coloca
 const F=new Uint8Array(0x10000);for(const [a,n] of areas)for(let i=0;i<n;i++)F[a+i]=1;const pos={},ent={};
 const cabe=(a,n)=>{for(let i=0;i<n;i++)if(!F[a+i])return false;return true};const marca=(a,n,v)=>{for(let i=0;i<n;i++)F[a+i]=v};
 const acha=n=>{let mel=-1,mt=1e9;for(const [a,t] of areas){let i=a;while(i<a+t){while(i<a+t&&!F[i])i++;let j=i;while(j<a+t&&F[j])j++;if(j-i>=n&&(j-i)<mt+(a>=0x100?1000:0)){mt=j-i+(a>=0x100?1000:0);mel=i}i=j}}return mel};
 const V=blocos.filter(b=>b.v),N=blocos.filter(b=>!b.v).sort((a,b)=>tamc(b.c)-tamc(a.c));let pass=0;
 const vets=new Set(vet);
 const rec=i=>{if(++pass>60000)return false;if(i==V.length){const ps=[];const D=[...N,...V.filter(b=>b.jp)].sort((a,b)=>tamc(b.c)-tamc(a.c));for(const b of D){const n=tamc(b.c);const p=acha(n);if(p<0){for(const [q,m] of ps)marca(q,m,1);return false}marca(p,n,0);ps.push([p,n]);pos[b.nome]=p}return true}
  const b=V[i],n=tamc(b.c);for(const jp of [0,1])for(const v of [...vets]){const m=jp?3:n;if(!cabe(v,m))continue;marca(v,m,0);vets.delete(v);b.jp=jp;ent[b.nome]=v;if(!jp)pos[b.nome]=v;if(rec(i+1))return true;marca(v,m,1);vets.add(v)}return false};
 if(!rec(0))return err('sem espaco: precisa de '+blocos.reduce((t,b)=>t+tamc(b.c),0)+' bytes');
 const stoA=jun?pos[jun.nome]+2:pos.sto;const rem=[];const mont=c=>c.flatMap(x=>x=='sto'?w16(stoA):typeof x=='string'?w16(pos[x.slice(2)]):[x]);
 const bancoDe=a=>{for(const [x,n,b] of areas)if(a>=x&&a<x+n)return b;return 0};const fis=a=>a<0x4000?a:bancoDe(a)*0x4000+(a&0x3fff);
 for(const b of blocos){rem.push([fis(pos[b.nome]),mont(b.c)]);if(b.v&&b.jp)rem.push([ent[b.nome],[0xc3,...w16(pos[b.nome])]])}
 for(const s of sit){const z=n=>Array(n).fill(0);if(s.mod=='nada')continue;if(s.mod){const a=s.mod=='emb'?pos[s.alvo]:pos[s.nome];rem.push([s.ph,[s.mod=='call'?0xcd:0xc3,...w16(a),...z(s.mod=='jp'?0:s.seg-3)]])}else rem.push([s.ph,[0xc7|ent[s.nome],...z(s.seg-1)]])}
 for(const [i,[s,n]] of correntes.entries())rem.push([s.ph,[0xc3,...w16(pos['cad'+i]),0]]);
 rem.sort((a,b)=>a[0]-b[0]);for(let i=1;i<rem.length;i++)if(rem[i-1][0]+rem[i-1][1].length>rem[i][0])return err('remendos se cruzam');for(const [a] of rem)if(a>=0x1fe00)return err('remendo longe demais');
 const regs=[...regcop.map(([k,a])=>[0x80|k,a]),...[...regT].map(k=>[0xc0|k,S+35+k])];
 return {tipo:'remendo',bg:sim?sim.bg:dado.length?S:0,sp:sim?sim.sp:dado.length?S+16:0,regs,rem,S,W,comum,soreg:!dado.length,falta:falta.filter(k=>!regT.has(k)),bytes:rem.reduce((t,[a,c])=>t+c.length+3,0)}}
const remendo0=remendo;remendo=function(o,op={}){const r=remendo0(o,op);if(r.erro&&r.erro.startsWith('sem espaco')){const q=remendo0(o,{...op,lo0:1});if(!q.erro)return q}return r};
module.exports={simples,remendo,copia,ponteiro,regsRam};
if(require.main===module){const cp=require('child_process');const [,,pre,filtro]=process.argv;const T=Object.values(require('./junta.js').le(pre));const C={};let mx=0;
 for(const o of T){if(o.erro){C['erro do rastro']=(C['erro do rastro']||0)+1;continue}if(filtro&&!new RegExp(filtro,'i').test(o.nome))continue;const s=simples(o);let r;try{r=remendo(o)}catch(e){r={erro:'FALHA '+e.stack.slice(0,200)}}if(filtro)console.log(o.nome,JSON.stringify(s),JSON.stringify(r.rem?{...r,rem:r.rem.map(([a,c])=>a.toString(16)+':'+Buffer.from(c).toString('hex'))}:r));const k=(s?'copia':'sem copia')+' / '+(r.erro?r.erro.replace(/[0-9]+ bytes/,'N').replace(/desviar .*/,'desviar').replace(/31: .*/,'31'):'remendo'+(r.rem.some(([a])=>a>=0x8000)?' alem de 32k':''));C[k]=(C[k]||0)+1;if(r.bytes>mx)mx=r.bytes}
 console.log(Object.entries(C).sort((a,b)=>b[1]-a[1]).map(([k,v])=>v+' '+k).join('\n'));console.log('maior ficha',mx)}
