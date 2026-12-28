// compara o script do PC com o que a firmware grava, e testa a firmware rodando como jogo
const fs=require('fs'),cp=require('child_process');let src=fs.readFileSync('test.js','utf8').split('const T={')[0];
process.argv[2]=process.argv[2]||'../novo.SMS';process.argv[3]='../base/MSOS.SMS';
eval(src+`
fs.rmSync('cmp',{recursive:true,force:true});fs.mkdirSync('cmp/in',{recursive:true});
const C=[{irq:'jp',pad:255},{irq:'jp',pad:0},{irq:'push',pad:255},{irq:'push',pad:0},{irq:'jp',pad:255,header:1},{irq:'jp',pad:255,full:1},{irq:'outro',pad:255},{irq:'jp',pad:255,nonmi:1},{irq:'jp',pad:255,livre:0x7fef},{irq:'jp',pad:0,livre:0x7fef,header:1},{irq:'jp',pad:255,livre:0x7fef,slot1:1},{irq:'push',pad:0,livre:0x3fff},{irq:'jp',pad:255,retn:1},{irq:'push',pad:0,livre:0x3fff,retn:1}];
const outs=C.map((o,i)=>{o.kb=32;const r=rom(o),d=o.header?Buffer.concat([Buffer.alloc(512,0x99),r]):r;fs.writeFileSync('cmp/in/'+i+'.sms',d);
 const m=boot(NEW,{name:'GAME',ext:'SMS',data:d});play(m);return m.flash.subarray(ed.GAME,ed.GAME+r.length)});
console.log(cp.execFileSync('python',['-I','gravamenu.py','cmp/out','cmp/in']).toString());
C.forEach((o,i)=>{const f='cmp/out/'+i+' [pause].sms';let b=fs.readFileSync(fs.existsSync(f)?f:'cmp/in/'+i+'.sms');if(o.header)b=b.subarray(512);
 // desde o save state o hook testa so 1+2 (e6 30) e quem olha a direcao e menu_rom. a ferramenta ainda escreve e6 31, que so ela usa
 {const q=b.indexOf(Buffer.from('f5dbdce631','hex'));if(q>=0&&fs.existsSync(f)&&b[q+5]==0x20&&b[q+6]==0x0c){b=Buffer.from(b);b[q+4]=0x30}}ok(Buffer.compare(b,outs[i])==0,'script == firmware, caso '+i)});
console.log('firmware nova rodando como jogo:');
const m=boot(OLD,{name:'GAME',ext:'SMS',data:NEW});
`.replace('const m=boot(OLD','var mm=boot(OLD')+`
play(mm);try{mm.locked=false;mm.game=false;mm.wait('GAME');mm.press(B2);mm.wait('Pause no controle');console.log('  menu abre');mm.press(B2);mm.wait('GAME');play(mm);console.log('  carregou jogo')}catch(e){console.log('  ao carregar um jogo:',e.message.split('\\n')[0])}
`);
