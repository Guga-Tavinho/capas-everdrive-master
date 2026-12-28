const fs=require('fs');let src=fs.readFileSync('test.js','utf8').split('const T={')[0].replace("'./ed'","'./ed_upd'");const [,,de,para]=process.argv;process.argv[3]=de;process.argv[2]=para;
eval(src+`
let fails2;const jogo=rom({irq:'jp',pad:255});
const m=ed.machine(OLD,ed.sd([{name:'FIRM~1',ext:'MSO',lfn:'MSOS-pause.mso',data:NEW},{name:'GAME',ext:'SMS',data:jogo},{name:'SAVE',ext:'',dir:1,data:Buffer.alloc(512)}],4));
const at=t=>{if(!m.run(6e7,()=>m.frame%8==0&&m.text().includes(t)))throw Error('nao apareceu '+t+m.text())};
const idle=()=>{const p=(m.polls||0)+4;m.run(4e7,()=>m.polls>=p)};const p=k=>{idle();m.joy=0xff&~k;const f=m.frame+6;m.run(1e8,()=>m.frame>=f);m.joy=0xff;idle()};
at('Press any key');p(B1);at('MSOS-pause.mso');p(B1);at('Atualizar firmware');p(DN);
idle();m.joy=0xff&~B1;let f=m.frame+4;m.run(1e8,()=>m.frame>=f);m.joy=0xff;
const pronto=m.run(9e7,()=>m.unl&&m.locked&&m.z.pc==0);ok(pronto,'atualizacao terminou e reiniciou');
ok(Buffer.compare(m.flash.subarray(0x10000,0x18000),NEW)==0,'firmware gravada confere byte a byte');
ok(m.flash.subarray(0,0x10000).every(x=>x==255),'nada gravado fora da area da firmware');
at('MSOS-pause.mso');p(B2);at('Menu principal');idle();const tem=/Pause (cima\\+1\\+2|no controle): sim/.test(m.text());console.log('  menu com opcao de pause:',tem);
p(B2);at('GAME');p(DN);p(B1);at('Carregar e iniciar');idle();m.joy=0xff&~B1;f=m.frame+4;m.run(1e8,()=>m.frame>=f);m.joy=0xff;
ok(m.run(6e7,()=>m.game&&m.locked),'jogo carrega na firmware instalada');frames(m,5);
const h=k=>{m.joy=0xff&~k;frames(m,10);m.joy=0xff;frames(m,10)};h(UP|B1|B2);ok(m.ram[PA]==(tem?1:0),'cima+1+2: '+m.ram[PA]+' pause');
`);

