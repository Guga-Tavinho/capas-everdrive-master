// menu de cheats, gravacao e jogo de verdade. uso: node cheats_t.js w W [regex]
const B=require('./base.js');const {fs}=B;const P=__dirname+'/../emu/';const ed=require('../emu/ed');
const SRC=fs.readFileSync(P+'test.js','latin1').replace('data:Buffer.alloc(512)','data:opt.save||Buffer.alloc(512)');const pre=SRC.slice(0,SRC.indexOf('function check('));
const g5=fs.readFileSync(__dirname+'/grava5.js','latin1');const ent=new Function(g5.slice(g5.indexOf('const entrada='),g5.indexOf('module.exports'))+';return entrada')();
const NEW=__dirname+'/../novo.SMS',fic=fs.readFileSync('save-states.dat'),che=fs.readFileSync(process.env.CHE||'cheats-jogos.dat');let falhas=0,oks=0;const ok=(c,t)=>{if(c)oks++;else{falhas++;console.log('  FALHA '+t)}};
const soma=B.soma,chave=r=>[soma(r.subarray(0,0x200)),r.length>=0x8000?soma(r.subarray(0x7e00,0x8000)):0];
const setor=r=>{const k=chave(r);for(let b=0;b<che.length;b+=129*512)for(let i=0;i<128;i++)if(che.readUInt16LE(b+i*4)==k[0]&&che.readUInt16LE(b+i*4+2)==k[1]&&b+(i+2)*512<=che.length)return che.subarray(b+(i+1)*512,b+(i+2)*512)};
const itens=s=>{const o=[];let p=2;while(s[p]){const q=s.indexOf(0,p),nome=s.toString('latin1',p,q);p=q+1;const ram=s.subarray(p+1,p+1+s[p]);p+=1+s[p];const rom=s.subarray(p+1,p+1+s[p]);p+=1+s[p];o.push({nome:nome.slice(4).trim(),ram,rom})}return o};
const escr=c=>{const o=[];let a=0;for(let i=0;i<c.length;)if(c[i]==0x3e){a=c[i+1];i+=2}else if(c[i]==0xaf){a=0;i++}else if(c[i]==0x32){o.push([c.readUInt16LE(i+1),a]);i+=3}else throw Error('codigo');return o};
const liga=(rom,op={})=>{const A=process.argv;process.argv=[A[0],A[1],NEW,__dirname+'/../base/MSOS.SMS'];const {boot,play}=new Function('require','process',pre+';return {boot,play}')(x=>require(x=='./ed'?'../emu/ed':x),process);process.argv=A;
 const spc=16,cl=n=>Math.max(1,Math.ceil(n/512/spc)),n=cl(rom.length),save=Buffer.alloc(512);const mais=[];let c=3+n;if(!op.semf){ent(save,'SAVE-S~1DAT','save-states.dat',c,fic.length);c+=cl(fic.length);mais.push({name:'ZZZ',ext:'BIN',data:fic})}
 if(!op.semc){const CH=op.che||che;let e=0;while(save[e])e+=32;ent(save.subarray(e),'CHEATS~1DAT','cheats-jogos.dat',c,CH.length);mais.push({name:'YYY',ext:'BIN',data:CH})}
 if(op.outro)mais.push({name:'OUTRO',ext:'SMS',data:op.outro});const m=boot(fs.readFileSync(NEW),{name:'GAME',ext:op.ext||'SMS',data:rom},{spc,save,mais});return {m,play}};
const abreCheats=m=>{m.press(16);m.wait('Carregar e iniciar');m.idle();m.press(2);m.press(2);m.press(16);m.idle()};
// marca os da lista (posicoes) e volta para o menu de arquivos
const marca=(m,l,atual=0)=>{for(const i of l){while(atual<i){m.press(2);atual++}while(atual>i){m.press(1);atual--}m.press(16);m.idle()}return atual};
const sai=m=>{m.press(32);m.wait('Carregar e iniciar');m.idle()};
const joga=m=>{m.joy=0xff&~16;const f=m.frame+4;m.run(1e8,()=>m.frame>=f);m.joy=0xff;if(!m.run(6e7,()=>m.game))throw Error('jogo nao iniciou\n'+m.text());return Buffer.from(m.flash.subarray(ed.GAME,ed.GAME+0x100000))};
const cab=r=>Math.ceil(r.length/512)%2?r.subarray(512):r;
module.exports={B,ed,liga,abreCheats,marca,sai,joga,setor,itens,escr,chave,cab};
if(require.main===module){const [,,w,W,re]=process.argv;const V=process.env.MUDOU&&fs.readFileSync('cheats-jogos.v23.dat');const velho=k=>{for(let b=0;b<V.length;b+=129*512)for(let i=0;i<128;i++)if(V.readUInt16LE(b+i*4)==k[0]&&V.readUInt16LE(b+i*4+2)==k[1])return V.subarray(b+(i+1)*512,b+(i+2)*512)};const J=B.L.filter(g=>(!V||(r=>{const s=setor(r),v=velho(chave(r));return s&&(!v||!v.equals(s))})(cab(fs.readFileSync('../sd/roms/'+g.id))))&&(!re||new RegExp(re,'i').test(g.nome))&&setor(cab(fs.readFileSync('../sd/roms/'+g.id)))).sort((a,b)=>a.id<b.id?-1:1).filter((g,i,L)=>{const c=g=>chave(cab(fs.readFileSync('../sd/roms/'+g.id))).join();return L.findIndex(h=>c(h)==c(g))==i});
for(let q=+w;q<J.length;q+=+W){const g=J[q];falhas=oks=0;try{const rom=fs.readFileSync('../sd/roms/'+g.id),R=cab(rom),s=setor(R),I=itens(s),lim=s[1];console.log('#',g.nome,I.length,'cheats, limite',lim);
 const {m,play}=liga(rom);
 // sem cheats: igual ao que a versao 10 grava, fora o banco 63
 const base=(()=>{const x=liga(rom);x.play(x.m);return Buffer.from(x.m.flash.subarray(ed.GAME,ed.GAME+0x100000))})();
 abreCheats(m);const t=m.text();ok(t.includes('Cheats')&&I.every(i=>t.includes('[ ] '+i.nome)),'mostra os cheats desmarcados\n'+t);if(q==+w)m.png('ch/'+g.id+'_1.png');
 // marca todos os que cabem, na ordem; os que nao cabem tem de ser recusados
 const lig=[];let tam=0,at=0;for(let i=0;i<I.length;i++){at=marca(m,[i],at);const cabe=tam+I[i].ram.length<=lim;const T=m.text();if(cabe){lig.push(i);tam+=I[i].ram.length}ok(T.includes((cabe?'[x] ':'[ ] ')+I[i].nome)&&T.includes('Sem espaco')==!cabe,(cabe?'marcou ':'recusou ')+I[i].nome+'\n'+T)}
 if(q==+w)m.png('ch/'+g.id+'_2.png');
 // desmarca e marca de novo o primeiro
 at=marca(m,[lig[0]],at);ok(m.text().includes('[ ] '+I[lig[0]].nome),'desmarcou');at=marca(m,[lig[0]],at);ok(m.text().includes('[x] '+I[lig[0]].nome),'marcou de novo');
 sai(m);m.press(2);m.press(2);m.press(16);m.idle();ok(lig.every(i=>m.text().includes('[x] '+I[i].nome)),'continua marcado ao abrir de novo');sai(m);
 const F=joga(m);
 let org=Buffer.alloc(0);
 const ram=Buffer.concat(lig.map(i=>I[i].ram));const hp=F.readUInt16LE(0x39),bp=base.readUInt16LE(0x39);const nv=Buffer.from('f5dbdce630200c3afefff53e3f32feffcd','hex');const tem=(x,p)=>x.subarray(p,p+13).equals(nv.subarray(0,13));const outro=!tem(base,bp)&&ram.length;if(outro){const q=F.indexOf(ram,hp)-hp;console.log('   hook em outro formato: cheats a',q,'bytes do comeco');ok(q>0&&q<60,'codigo dos cheats dentro do hook')}const semh=!tem(base,bp)&&!ram.length;if(semh)console.log('   jogo sem o menu da firmware: so os bytes dos cheats podem mudar');
 ok(outro||(semh?hp==bp:tem(base,bp)&&tem(F,hp)),'hook no lugar: sem cheats '+bp.toString(16)+', com '+hp.toString(16));ok(outro||F.subarray(hp+19,hp+19+ram.length).equals(ram),'codigo dos cheats dentro do hook');
 let esp=Buffer.from(base);const hl=g.hook.length/2;if(!semh){esp.fill(R[bp],bp,bp+hl);R.copy(esp,bp,bp,bp+hl);org=base.subarray(bp+19,bp+hl);if(outro){F.copy(esp,bp,bp,bp+hl+ram.length);F.copy(esp,hp,hp,hp+hl+ram.length)}else{nv.copy(esp,hp);base.copy(esp,hp,bp,bp+19);if(hp>=0x4000){Buffer.from([0xcd,hp+16&255,hp+16>>8,0x32,0xfe,0xff]).copy(esp,hp+13)}ram.copy(esp,hp+19);org.copy(esp,hp+19+ram.length)}esp.writeUInt16LE(hp,0x39)}
 for(const i of lig){const r=I[i].rom;for(let p=0;p<r.length;){const n=r[p]&127,a=r[p+1]*512+(r[p]>>7)*256+r[p+2];r.copy(esp,a,p+3,p+3+n);p+=3+n}}
 const d=[];for(let i=0;i<0x100000;i++)if(F[i]!=esp[i])d.push(i.toString(16));ok(!d.length,'flash como esperado, diferentes '+d.length+' '+d.slice(0,12));
 for(let i=hp;i<hp+19+ram.length+org.length;i++)if(i>=bp+hl||i<bp){if(R[i]!=0&&R[i]!=255){console.log('  aviso: hook sobre',R.subarray(i,hp+19+ram.length+org.length).toString('hex'),R.subarray(i,hp+19+ram.length+org.length).toString('latin1').replace(/[^ -~]/g,'.'));break}}
 // joga: os enderecos ficam no valor, o jogo nao reinicia, e tudo continua funcionando
 const mk=f=>{const k=B.novo(f);const z=k.get();Buffer.from(m.sram).copy(z.sram);k.set(z);return k};
 const vals=lig.flatMap(i=>escr(I[i].ram));const ult={};for(const [a,v] of vals)ult[a&0x1fff]=v;
 const k=mk(F),k0=mk(base),r1=B.rnd(3),r2=B.rnd(3);const falta=q=>{let f=0;for(let z=0;z<q;z++){const v={};k.onwr=(a,x)=>{const c=outro?F.indexOf(ram,hp):hp+19;if(k.z.pc>=c&&k.z.pc<=c+ram.length)v[a]=x};const i0=k.irqs;k.go(1);k.onwr=null;if(k.irqs==i0)continue;for(const a in ult)if(v[a]!==ult[a])f++}return f};
 let dif=0,n=0;k.go(200);k0.go(200);for(let v=0;v<8;v++){for(const [x,r] of [[k,r1],[k0,r2]]){B.abre(x);B.joga(x,r,8)}n+=20*Object.keys(ult).length;dif+=falta(20);k0.go(20)}
 console.log('   quadros sem o cheat',dif,'de',n,'; interrupcoes',k.irqs,k0.irqs,'reinicios',k.volta||0,k0.volta||0,'cores na tela',new Set([...k.cram]).size);ok(!n||dif<n*.1,'cheat escreve o tempo todo');ok(!k.volta||k0.volta,'nao reinicia');ok(k.irqs>k0.irqs*.9,'interrupcoes');
 // save feito com cheats carrega sem eles, e o contrario (o hook fica em outro lugar)
 const tenta=(x,t)=>{let r='';for(let i=0;i<12;i++){const a=x.get().sram[0x4400];if(t==0x32){const z=x.get();z.sram[0x4400]=0;x.set(z)}r=B.combo(x,t);if(r=='ok'&&(t==0x34||x.get().sram[0x4400]==0x51))return 'ok';x.go(23)}return r+'?'};
 const passa=(de,para,nm)=>{const a=tenta(de,0x32);const sv=de.get();const z=para.get();sv.sram.copy(z.sram);para.set(z);para.volta=0;const c=tenta(para,0x34);const i0=para.irqs;para.go(120);const igual=B.cd(para.cram,sv.cram);ok(a=='ok'&&c=='ok'&&!para.volta&&para.irqs-i0>40,nm+': salvou '+a+', carregou '+c+', voltas '+(para.volta||0)+', interrupcoes '+(para.irqs-i0));return igual};
 if(+g.menu){k.volta=k0.volta=0;passa(k0,k,'sem cheats > com cheats');for(const a in ult);k.go(5);ok(falta(10)<=2*Object.keys(ult).length,'cheat volta a valer depois de carregar');passa(k,k0,'com cheats > sem cheats');passa(k,k,'com cheats > com cheats');
  k.joy=255&~0x31;k.go(420);k.joy=255;k.go(30);ok(!!k.volta,'5 segundos volta ao menu')}
 }catch(e){falhas++;console.log('  ERRO '+String(e.stack).slice(0,600))}console.log('  ok',oks,'falhas',falhas)}}
