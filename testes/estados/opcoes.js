// as quatro combinacoes de Pause e Save State, com a firmware de verdade e um jogo de verdade. uso: node opcoes.js w W '<regex>'
const B=require('./base.js');const {fs}=B;const P=__dirname+'/../emu/';const ed=require('../emu/ed');const G5=require('./grava5.js');
const SRC=fs.readFileSync(P+'test.js','latin1').replace('data:Buffer.alloc(512)','data:opt.save||Buffer.alloc(512)');const pre=SRC.slice(0,SRC.indexOf('function check('));
const g5=fs.readFileSync(__dirname+'/grava5.js','latin1');const ent=new Function(g5.slice(g5.indexOf('const entrada='),g5.indexOf('module.exports'))+';return entrada')();
const NEW='../novo.SMS',V5='../v5.SMS',dat=fs.readFileSync('save-states.dat');let falhas=0;const ok=(c,t)=>{console.log((c?'  ok    ':'  FALHA ')+t);if(!c)falhas++};
const liga=(rom)=>{const A=process.argv;process.argv=[A[0],A[1],NEW,__dirname+'/../base/MSOS.SMS'];const {boot,play}=new Function('require','process',pre+';return {boot,play}')(x=>require(x=='./ed'?'../emu/ed':x),process);process.argv=A;
 const spc=16,n=Math.max(1,Math.ceil(rom.length/512/spc)),save=Buffer.alloc(512);ent(save,'SAVE-S~1DAT','save-states.dat',3+n,dat.length);const m=boot(fs.readFileSync(NEW),{name:'GAME',ext:'SMS',data:rom},{spc,save,mais:[{name:'ZZZ',ext:'BIN',data:dat}]});return {m,play}};
const NM={p:'Pause no controle',e:'Save State',v:'Voltar ao menu'},UPS={p:3,e:2,v:1};const menu=(m,op)=>{m.press(32);m.wait('Menu principal');m.idle();for(const k in op)if(m.text().includes(NM[k]+': sim')!=op[k]){for(let i=0;i<UPS[k];i++)m.press(1);m.press(16);for(let i=0;i<UPS[k];i++)m.press(2);m.idle()}const r=Object.keys(op).every(k=>m.text().includes(NM[k]+(op[k]?': sim':': nao')));m.press(32);m.wait('GAME');return r};
const difs=(a,b,n)=>{const d=[];for(let i=0;i<n;i++)if(a[i]!=b[i])d.push(i);return d};
const J=B.L.filter(g=>g.menu&&new RegExp(process.argv[4],'i').test(g.nome));for(let q=+process.argv[2];q<J.length;q+=+process.argv[3]){const g=J[q];const rom=fs.readFileSync('../sd/roms/'+g.id);console.log('#',g.nome);
 const r5=G5(V5,rom,dat).jogo,r5s=G5(V5,rom,null).jogo;const mir=/miracle/i.test(g.nome);
 for(let c=7;c>=0;c--){const p=!!(c&4),e=!!(c&2),vt=!!(c&1);const nm='pause '+(p?'sim':'nao')+', save '+(e?'sim':'nao')+', volta '+(vt?'sim':'nao');const {m,play}=liga(rom);ok(menu(m,{p,e,v:vt}),nm+': menu mostra');play(m);const J6=Buffer.from(m.flash.subarray(ed.GAME,ed.GAME+0x100000)),S=Buffer.from(m.sram);
  if(p||e||vt){const d=difs(J6,e?r5:r5s,0x100000),b=d.filter(i=>i>=0xfc000),r=d.filter(i=>i<0xfc000);ok((mir&&!e?r.every(i=>J6[i]==rom[i]):!r.length)&&b.length==(e?0:1)+(vt?(p?0:4):(p?1:2)),nm+': gravou o esperado, '+r.length+' bytes no jogo e '+b.length+' no banco 63 diferentes da versao 5')}
  else ok(!difs(J6,rom,rom.length).length,nm+': jogo gravado sem nenhuma mudanca');
  ok(e||S[0x4300]!=0x51,nm+': ficha '+(S[0x4300]==0x51?'sim':'nao'));
  // joga com a imagem e a ram com bateria que a firmware deixou
  const k=B.novo(J6);{const s=k.get();S.copy(s.sram);k.set(s)}const rn=B.rnd(7);k.go(300);B.joga(k,rn,6);B.abre(k);B.joga(k,rn,6);const est=()=>k.get().sram.subarray(0x4400);const ant=Buffer.from(est());
  const tenta=t=>{let r='';for(let i=0;i<10;i++){r=B.combo(k,t);if(r!='ok'||t==0x32&&est().equals(ant)){k.go(23);continue}return 'ok'}return r=='ok'?'recusou':r};
  if(e){const a=tenta(0x32);const s1=k.get(),cor=B.hx(s1.cram);ok(a=='ok',nm+': baixo+1+2 salvou '+a);B.joga(k,rn,25);for(let i=0;i<20&&B.hx(k.cram)==cor;i++){B.abre(k);B.joga(k,rn,8)}const outra=B.hx(k.cram)!=cor;const c=tenta(0x34);const n=B.cd(k.cram,s1.cram);ok(c=='ok'&&!n,nm+': esquerda+1+2 carregou '+c+(outra?', havia outras cores na tela':'')+(n?', cores diferentes '+n:', cores iguais'))}
  else{ok(B.combo(k,0x32)=='sem hook'&&est().equals(ant),nm+': baixo+1+2 nao salva nem para o jogo');ok(B.combo(k,0x34)=='sem hook',nm+': esquerda+1+2 nao carrega')}
  k.go(30);let v=0;const n0=k.nmi;k.joy=255&~0x31;for(let i=0;i<12;i++){k.go(1);v+=B.no(k)}k.joy=255;k.go(30);const preso=B.no(k),i1=k.irqs;k.go(30);const pau=k.nmi>n0||preso;ok((p||vt?v>3:v==0)&&pau==p&&(p||k.irqs>i1),nm+': cima+1+2 '+(v?'para enquanto segura, ':'')+(pau?'e pausa':'nao pausa'));
  k.joy=255&~0x31;k.go(420);k.joy=255;k.go(30);ok(!!k.volta==vt,nm+': 5 segundos '+(k.volta?'volta ao menu':'segue no jogo'))}}
console.log('falhas: '+falhas);
