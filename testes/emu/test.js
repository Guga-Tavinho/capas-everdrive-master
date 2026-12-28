const fs=require('fs'),ed=require('./ed');
const NEW=fs.readFileSync(process.argv[2]),OLD=fs.readFileSync(process.argv[3]);
const UP=1,DN=2,B1=16,B2=32;let fails=0;
const ok=(c,t)=>{console.log((c?'  ok    ':'  FALHA ')+t);if(!c)fails++};
function rom(o){const r=Buffer.alloc((o.kb||64)*1024);for(let i=0;i<r.length;i++)r[i]=(i*7+(i>>8)*13+(i>>14)*31)&255|1;
 r.fill(o.pad,0,0x100);const put=(a,...b)=>Buffer.from(b).copy(r,a);
 put(0,0xf3,0xed,0x56,0xc3,0x00,0x01);
 const body=[0xf5,0xdb,0xbf,0xe5,0x21,0x00,0xc1,0x34,0xe1,0xf1,0xfb,0xc9]; // conta quadros em C100
 if(o.irq=='jp'){put(0x38,0xc3,0x80,0x01);put(0x180,...body)}else if(o.irq=='push')put(0x38,...body);else if(o.irq=='exaf')put(0x38,0x08,0xdb,0xbf,0xe5,0x21,0x00,0xc1,0x34,0xe1,0x08,0xfb,0xc9);else if(o.irq=='di')put(0x38,0xf3,...body);else if(o.irq=='jr'||o.irq=='jrcod'){put(0x38,0x18,0x70);put(0xaa,...body);r[0x3a]=o.irq=='jr'?o.pad:0x21}else if(o.irq=='dijr'){put(0x38,0xf3,0x18,0x6f);put(0xaa,...body)}else if(o.irq=='sp')put(0x38,0xed,0x73,0x10,0xc1,...body);else put(0x38,0xcb,0x47,...body);
 if(!o.nonmi)put(0x66,0xf5,0xe5,0x21,0x01,0xc1,0x34,0xe1,0xf1,0xed,0x45); // conta pauses em C101
 if(o.retn)put(0x66,0xed,0x45);
 if(o.livre!==undefined){r.fill(o.pad,o.livre-50,o.livre+1);o.full=1}if(o.slot1)put(o.slot1===true||o.slot1===1?0x5000:o.slot1,...(o.b1?[0x3e,1]:[]),0x32,0xfe,0xff);if(o.cal){put(0x40b,...r.subarray(0x66,0x72));put(0x66,0xc3,0x0b,0x04)}
 if(o.full){for(let i=6;i<0x100;i++)if(r[i]==o.pad)r[i]=0x40+(i&31)}
 // main: sp, zera C100/C101, liga video/irq, ei, soma regs para detectar corrupcao
 put(0x100,0x31,0xf0,0xdf,0x21,0,0,0x22,0x00,0xc1,0x01,0x34,0x12,0x11,0x78,0x56,0x3e,0x5a,0xfb,0xfe,0x5a,0x20,0x02,0x18,0xfa,0x3e,0xee,0x32,0x02,0xc1,0x18,0xf5);
 return r}
function boot(os,file,opt={}){const files=[file,...(opt.mais||[]),{name:'SAVE',ext:'',dir:1,data:Buffer.alloc(512)}];
 const m=ed.machine(os,ed.sd(files,opt.spc||2));
 m.idle=()=>{if(m.game)return;const p=(m.polls||0)+3;if(!m.run(4e7,()=>m.polls>=p))throw Error('menu travado')};
 m.press=(k,n=6)=>{m.idle();m.joy=0xff&~k;const f=m.frame+n;m.run(1e8,()=>m.frame>=f);m.joy=0xff;const g=m.frame+6;m.run(1e8,()=>m.frame>=g)};
 m.wait=t=>{if(!m.run(4e7,()=>m.frame%8==0&&m.text().includes(t)))throw Error('nao apareceu: '+t+'\n'+m.text())};
 m.wait('Press any key');m.press(B1);m.wait('GAME');return m}
function play(m){m.press(B1);m.wait('Carregar e iniciar');m.idle();m.joy=0xff&~B1;const f=m.frame+4;m.run(1e8,()=>m.frame>=f);m.joy=0xff;
 if(!m.run(4e7,()=>m.game))throw Error('jogo nao iniciou\n'+m.text());const g=m.frame+5;m.run(1e8,()=>m.frame>=g)}
const frames=(m,n)=>{const g=m.frame+n;m.run(1e8,()=>m.frame>=g)};
const FR=0x100,PA=0x101;
function check(name,o,want){console.log(name);let r=rom(o),d=r;if(o.header)d=Buffer.concat([Buffer.alloc(512,0x99),r]);
 const m=boot(o.old?OLD:NEW,{name:'GAME',ext:o.ext||'SMS',lfn:o.lfn,data:d},o);if(o.off){poe(m,{p:0,e:0,v:0})}
 play(m);const got=m.flash.subarray(ed.GAME,ed.GAME+r.length);const diff=[];for(let i=0;i<r.length;i++)if(got[i]!=r[i])diff.push(i);
 if(!want)ok(diff.length==0,'jogo gravado sem nenhuma mudanca');
 else{ok(diff.length>0&&diff.every(i=>i<0x100||(o.livre!==undefined&&i<=o.livre&&i>o.livre-32)),'so mudou o esperado: '+diff.length+' bytes, de 0x'+(diff[0]||0).toString(16)+' a 0x'+(diff.at(-1)||0).toString(16));
  const free=diff.filter(i=>i<0x38||i>0x3a);ok(free.every(i=>r[i]==o.pad),'fora de 0x38-0x3A so usou bytes vazios')}
 const c=m.ram;const f0=c[FR];frames(m,10);ok(((c[FR]-f0)&255)==10,'jogo roda (1 contagem por quadro)');
 for(const k of [UP|B1,UP|B2,B1|B2,UP,DN|B1|B2]){m.press(k)}ok(c[PA]==0,'combinacoes incompletas nao pausam');
 m.press(UP|B1|B2,20);ok(c[PA]==(want?1:0),want?'cima+1+2 segurado pausa 1 vez':'cima+1+2 nao faz nada');
 if(want){m.press(UP|B1|B2);ok(c[PA]==2,'de novo despausa');
  m.joy=0xff&~(UP|B1|B2);frames(m,5);m.joy=0xff&~UP;frames(m,1);m.joy=0xff&~(UP|B1|B2);frames(m,3);m.joy=0xff;frames(m,3);ok(c[PA]==3,'soltar e reapertar so parte conta 1 vez')}
 const p=c[PA];if(!o.nonmi){m.z.nmi();frames(m,3);ok(c[PA]==p+1,'botao do console continua funcionando')}
 const g=c[FR];frames(m,10);ok(((c[FR]-g)&255)==10&&c[0x102]==0&&m.z.b==0x12&&m.z.c==0x34&&m.z.d==0x56&&m.z.e==0x78&&m.z.sp>=0xdfe0,'registradores e pilha intactos');return m}
const NM={p:'Pause no controle',e:'Save State',v:'Voltar ao menu'},UPS={p:3,e:2,v:1};
function poe(m,op){m.press(B2);m.wait('Menu principal');m.idle();for(const k in op){const q=op[k]?'sim':'nao';if(!m.text().includes(NM[k]+': '+q)){for(let i=0;i<UPS[k];i++)m.press(UP);m.press(B1);m.wait(NM[k]+': '+q);for(let i=0;i<UPS[k];i++)m.press(DN);m.idle()}}m.press(B2);m.wait('GAME')}
function toggle(m){poe(m,{p:0,v:0})}
function volta(o){const nome=JSON.stringify(o);console.log('volta '+nome);const r=rom(o),outro=rom({irq:'push',pad:0});outro[0x4000]=0x77;
 const m=boot(NEW,{name:'GAME',ext:'SMS',data:r},{mais:[{name:'OUTRO',ext:'SMS',data:outro}]});play(m);const er=m.erb.filter(x=>x==0x1f0000).length;ok(er>0,'gravou o banco da volta ('+er+' setores)');
 const c=m.ram,ALL=UP|B1|B2;frames(m,20);m.psg=[];
 m.joy=0xff&~ALL;frames(m,200);ok(!m.volta,'segurar pouco nao volta');m.joy=0xff;frames(m,5);
 if(o.retn){const a=c[FR];frames(m,20);ok(c[FR]==a,'congelado')}else ok(c[PA]==1,'e pausa 1 vez');
 // suja o video e a sram do jogo
 m.regs[8]=0x55;m.regs[9]=0x33;m.regs[0]=0x36;m.sram[5]=0xab;m.cram.fill(0x3f);
 m.joy=0xff&~ALL;frames(m,400);ok(!m.volta&&(m.regs[1]&0x40)==0,'5 segundos: apagou a tela e espera soltar');
 ok(m.psg.slice(-4).join()=='159,191,223,255','som mudo');
 m.joy=0xff&~UP;frames(m,20);ok(!m.volta,'ainda com um botao');m.joy=0xff;ok(m.run(1e6,()=>m.volta),'reiniciou na firmware');
 ok(m.map().slice(0,2).join()=='4,5'&&m.map()[3]==0&&m.map()[4]==0,'bancos da firmware');
 m.wait('GAME');m.idle();const vr=m.regs;ok(vr[8]==0&&vr[9]==0,'video reiniciado');ok(m.sram[5]==0xab,'sram do jogo intacta');m.png('volta.png');m.sram[5]=0;
 const n=m.erb.length;m.press(DN);m.press(0);play(m);const s=m.flash.subarray(ed.GAME,ed.GAME+outro.length);ok(s[0x4000]==0x77,'carregou outro jogo pelo menu');ok(!m.erb.slice(n).includes(0x1f0000),'nao regravou o banco da volta');
 const f=c[FR];frames(m,10);ok(((c[FR]-f)&255)==10,'outro jogo roda');m.press(ALL);ok(c[PA]==1,'e pausa');m.joy=0xff&~ALL;frames(m,600);m.joy=0xff;ok(m.run(1e6,()=>m.volta==2),'e volta de novo');m.wait('GAME')}
const T={
o(){ // as opcoes ficam guardadas, valores antigos, e o banco da volta so e regravado quando mudam
 const r=rom({irq:'jp',pad:255}),ALL=UP|B1|B2;const m=boot(NEW,{name:'GAME',ext:'SMS',data:r});const le=()=>{m.press(B2);m.wait('Menu principal');m.idle();const t=m.text();m.press(B2);m.wait('GAME');return ['p','e','v'].map(k=>t.includes(NM[k]+': sim')?'sim':t.includes(NM[k]+': nao')?'nao':'?').join('/')};
 const sai=()=>{const v=m.volta||0;m.joy=0xff&~ALL;frames(m,420);m.joy=0xff;if(!m.run(3e6,()=>(m.volta||0)>v))throw Error('nao voltou');m.wait('GAME');m.idle()};const B63=()=>Buffer.from(m.flash.subarray(ed.GAME+0xfc000,ed.GAME+0x100000));const er=()=>m.erb.filter(x=>x==0x1f0000).length;const dif=(a,b)=>{let d=0;for(let i=0;i<a.length;i++)d+=a[i]!=b[i];return d};
 ok(le()=='sim/sim/sim','comeca com tudo ligado');play(m);const b0=B63();sai();
 poe(m,{p:0});let e=er();play(m);const b1=B63();ok(er()>e&&dif(b0,b1)==4,'desligar o pause regrava o banco da volta, '+dif(b0,b1)+' bytes');sai();ok(le()=='nao/sim/sim','com o pause desligado voltou ao menu, e continua desligado');
 e=er();play(m);ok(er()==e&&B63().equals(b1),'sem mudar a opcao nao regrava');sai();poe(m,{p:1});play(m);ok(B63().equals(b0),'religar deixa igual ao comeco');
 for(const [v,q] of [[0xa5,'nao/sim/sim'],[0xa4,'sim/sim/sim'],[0xa6,'sim/nao/sim'],[0xa7,'nao/nao/sim'],[0,'sim/sim/sim'],[0xff,'sim/sim/sim'],[0x5a,'sim/sim/sim'],[0xac,'sim/sim/sim']]){m.sram[0x4203]=v;sai();const l=le();ok(l==q,'valor guardado '+v.toString(16)+': pause/save/volta = '+l);play(m)}
 for(const [v,q] of [[0xa0,'sim/sim/nao'],[0xa1,'nao/sim/nao'],[0xa2,'sim/nao/nao'],[0xa3,'nao/nao/nao']]){m.sram[0x4203]=v;sai();const l=le();ok(l==q,'valor guardado '+v.toString(16)+': pause/save/volta = '+l);poe(m,{p:1,e:1,v:1});ok(m.sram[0x4203]==0xa4,'religar as tres guarda a4');play(m)}},
q(){ // as oito combinacoes: pause do jogo, 5 segundos, tempo parado
 const ALL=UP|B1|B2;for(const o of [{irq:'jp',pad:255},{irq:'push',pad:255,livre:0x3fff,slot1:1},{irq:'jp',pad:255,retn:1}])for(let c=0;c<8;c++){const p=c&1,e=c>>1&1,v=c>>2&1,nm=(o.retn?'congela':o.irq)+' pause '+p+' save '+e+' volta '+v+': ';const r=rom(o),m=boot(NEW,{name:'GAME',ext:'SMS',data:r});poe(m,{p,e,v});play(m);const R=m.ram,anda=()=>{const a=R[FR];frames(m,10);return (R[FR]-a)&255};
 const igual=!Buffer.compare(m.flash.subarray(ed.GAME,ed.GAME+r.length),r);ok(igual==!(p||e||v),nm+(igual?'jogo gravado sem mudanca':'jogo com o hook'));ok(anda()==10,nm+'roda');
 for(const k of [UP|B1,UP|B2,B1|B2,UP,DN,DN|B1])m.press(k);ok(!R[PA]&&anda()==10,nm+'combinacao parcial nao faz nada');
 m.joy=0xff&~ALL;frames(m,3);const seg=anda();frames(m,40);m.joy=0xff;frames(m,5);const dep=anda();
 ok(seg==(p||v?0:10),nm+(seg?'nao para':'para enquanto segura'));if(o.retn)ok(dep==(p?0:10),nm+(dep?'segue ao soltar':'fica congelado'));else ok(R[PA]==(p?1:0)&&dep==10,nm+'pausas do jogo '+R[PA]);
 if(p){m.press(ALL);ok(anda()==10&&(o.retn||R[PA]==2),nm+'o segundo toque despausa')}
 const n=R[PA];m.psg=[];m.joy=0xff&~ALL;frames(m,320);const ap=!(m.regs[1]&0x40);frames(m,100);m.joy=0xff;const vv=m.run(3e6,()=>m.volta);ok(!!vv==!!v,nm+'5 segundos '+(vv?'volta ao menu':'nao volta'));
 if(vv){m.wait('GAME');m.idle();play(m);ok(anda()==10,nm+'recarrega e roda')}else{frames(m,5);ok(p&&o.retn?anda()==0:anda()==10,nm+'continua no jogo, pausas '+(R[PA]-n));if(!o.retn)ok(R[PA]-n==(p?1:0),nm+'segurar conta '+(R[PA]-n)+' pausa');if(p&&o.retn)m.press(ALL)}
 if(!vv)ok(R[0x102]==0&&m.z.b==0x12&&m.z.c==0x34&&m.z.d==0x56&&m.z.e==0x78&&m.z.sp>=0xdfe0,nm+'registradores e pilha intactos')}},
a(){check('jp em 0x38, vazio FF',{irq:'jp',pad:255},1);check('jp em 0x38, vazio 00, 1 setor/cluster',{irq:'jp',pad:0,spc:1},1);check('push af/in a embutido, vazio FF',{irq:'push',pad:255},1)},
b(){check('push af/in a, vazio 00, 8 setores/cluster, 256 KB',{irq:'push',pad:0,spc:8,kb:256},1);check('com header de 512 bytes',{irq:'jp',pad:255,header:1},1);check('32 KB',{irq:'jp',pad:0,kb:32},1)},
c(){check('sem espaco livre',{irq:'jp',pad:255,full:1},0);check('interrupcao desconhecida',{irq:'outro',pad:255},0);check('sem rotina de pause',{irq:'jp',pad:255,nonmi:1},0);check('.gg nome longo',{irq:'jp',pad:255,ext:'GG',lfn:'GAME Longo.gg'},0);check('.gg nome longo, firmware antiga',{irq:'jp',pad:255,ext:'GG',lfn:'GAME Longo.gg',old:1},0);check('.sms nome longo',{irq:'jp',pad:255,lfn:'GAME Longo (Brazil).sms'},1)},
e(){check('espaco FF antes do cabecalho 7FF0',{irq:'jp',pad:255,livre:0x7fef},1);check('espaco 00 antes do cabecalho, header 512',{irq:'jp',pad:0,livre:0x7fef,header:1,spc:1},1);check('mesmo, mas o jogo troca o banco',{irq:'jp',pad:255,livre:0x7fef,slot1:1},0)},
f(){check('espaco FF no fim do banco 0, troca banco 1',{irq:'push',pad:255,livre:0x3fff,slot1:1},1);check('espaco 00 no fim do banco 0, 32KB',{irq:'jp',pad:0,livre:0x3fff,kb:32},1);check('rom de 8 KB',{irq:'jp',pad:255,kb:8},1);check('rom de 8 KB sem espaco',{irq:'jp',pad:255,kb:8,full:1},0)},
j(){for(const o of [{irq:'jp',pad:255},{irq:'push',pad:255,livre:0x3fff}]){o.retn=1;o.spc=2;console.log('congela '+o.irq);const r=rom(o),m=boot(NEW,{name:'GAME',ext:'SMS',data:r},o);play(m);const c=m.ram;const f0=c[FR];frames(m,10);ok(((c[FR]-f0)&255)==10,'jogo roda');
 for(const k of [UP|B1,UP|B2,B1|B2,UP])m.press(k);let a=c[FR];frames(m,5);ok(c[FR]!=a,'combinacao parcial nao congela');m.press(UP|B1|B2);a=c[FR];frames(m,60);ok(c[FR]==a,'congelou');m.press(UP|B1);m.z.nmi();frames(m,5);ok(c[FR]==a,'continua congelado');
 m.press(UP|B1|B2);a=c[FR];frames(m,10);ok(((c[FR]-a)&255)==10&&c[0x102]==0&&m.z.b==0x12&&m.z.e==0x78&&m.z.sp>=0xdfe0,'voltou, registradores intactos')}},
g(){for(const [n,a] of [['ex af + in a','exaf'],['di + push af','di'],['jr','jr'],['di + jr','dijr'],['ld (nn),sp','sp']])check(n,{irq:a,pad:255},1)},
h(){check('jr com codigo em 3a',{irq:'jrcod',pad:255},0);check('california games 2',{irq:'jp',pad:255,cal:1},0,1);for(const a of [0x4fff,0x4ffe,0x5001])check('troca de banco em '+a.toString(16),{irq:'jp',pad:255,livre:0x7fef,slot1:a},0)},
i(){check('ld a,1 antes: banco nao muda',{irq:'jp',pad:255,livre:0x7fef,slot1:0x5010,b1:1},1);check('jr, vazio 00',{irq:'jr',pad:0},1);check('ex af, fim do banco 0',{irq:'exaf',pad:255,livre:0x3fff,slot1:1},1)},
k(){for(const o of [{irq:'jp',pad:255},{irq:'push',pad:0,livre:0x7fef},{irq:'jp',pad:255,livre:0x3fff,slot1:1,retn:1}])volta(o)},
l(){ // 1 MB cobre o banco da volta: so pausa, e o proximo jogo grava de novo
 const g=rom({irq:'jp',pad:255,kb:1024}),p=rom({irq:'jp',pad:255});const m=boot(NEW,{name:'GAME',ext:'SMS',data:g},{spc:8,mais:[{name:'MENOR',ext:'SMS',data:p}]});play(m);ok(Buffer.compare(m.flash.subarray(ed.GAME+0x8000,ed.GAME+0x100000),g.subarray(0x8000))==0,'1 MB gravado inteiro');m.press(UP|B1|B2);ok(m.ram[PA]==1,'1 MB pausa');m.joy=0xff&~(UP|B1|B2);frames(m,900);ok(!m.volta,'1 MB nao volta ao menu');m.joy=0xff;frames(m,10);ok(m.ram[PA]==2,'segue so pausando')},
m(){const c=(o)=>{const r=rom(o);r[0x7fe0]=16;r[0x7fe9]=0x28;r.fill(0,0x7fea,0x7ff0);return r};const r=c({irq:'jp',pad:255});const m=boot(NEW,{name:'GAME',ext:'SMS',data:r});play(m);ok(m.flash.indexOf(Buffer.from([0x3e,0x3f,0x32,0xfe,0xff]),ed.GAME)<0,'codemasters usa o hook antigo');m.press(UP|B1|B2);ok(m.ram[PA]==1,'e pausa')},
d(){check('as tres opcoes desligadas no menu',{irq:'jp',pad:255,off:1},0);check('firmware antiga (referencia)',{irq:'jp',pad:255,old:1},0);
 console.log('menu');const m=boot(NEW,{name:'GAME',ext:'SMS',data:rom({irq:'jp',pad:255})});toggle(m);m.press(B2);m.wait('Pause no controle: nao');console.log(m.text().trimEnd());m.press(UP);m.press(UP);m.press(UP);m.press(B1);m.wait('Pause no controle: sim');ok(true,'liga e desliga, e o estado continua ao reabrir o menu')}};
try{T[process.argv[4]]()}catch(e){fails++;console.log('ERRO',e.stack)}
console.log('falhas: '+fails);process.exit(fails?1:0);
