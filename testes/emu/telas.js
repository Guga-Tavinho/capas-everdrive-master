// tira foto das telas do menu. uso: node telas6.js firmware prefixo
const fs=require('fs');const [,,FW,pre]=process.argv;let src=fs.readFileSync(__dirname+'/test.js','latin1').split('const T={')[0];process.argv[2]=FW;process.argv[3]='../base/MSOS.SMS';
eval(src+`const m=boot(NEW,{name:'GAME',ext:'SMS',data:rom({irq:'jp',pad:255})});const f=n=>{frames(m,20);m.png(pre+n+'.png');console.log('== '+n);console.log(m.text().trimEnd())};m.wait('GAME');f('lista');m.press(B2);m.wait('Menu principal');f('menu');m.press(DN);m.press(B1);m.wait('Suporte');f('sobre');`);
