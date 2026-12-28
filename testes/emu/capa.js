// mesma tela, com capa, na firmware publicada e na nova
const fs=require('fs');let src=fs.readFileSync('test.js','utf8').split('const T={')[0];process.argv[2]=process.argv[2]||'../novo.SMS';process.argv[3]='../base/MSOS.SMS';
eval(src+`const cov=fs.readFileSync('../base/action.cov');
const v=[OLD,NEW].map(os=>{const m=ed.machine(os,ed.sd([{name:'ACTION~1',ext:'SMS',lfn:'action.sms',data:rom({irq:'jp',pad:255})},{name:'OUTRO~1',ext:'SMS',lfn:'Outro Jogo.sms',data:rom({irq:'jp',pad:0})},{name:'ACTION~1',ext:'COV',lfn:'action.cov',data:cov}],4));
 const at=t=>{if(!m.run(6e7,()=>m.frame%8==0&&m.text().includes(t)))throw Error(t+m.text())};at('Press any key');const p=k=>{let a=m.polls+3;m.run(4e7,()=>m.polls>=a);m.joy=0xff&~k;a=m.frame+6;m.run(1e8,()=>m.frame>=a);m.joy=0xff;a=m.polls+4;m.run(4e7,()=>m.polls>=a)};
 p(B1);at('action');let a=m.polls+20;m.run(8e7,()=>m.polls>=a);const s1=Buffer.from(m.vram);p(DN);a=m.polls+20;m.run(8e7,()=>m.polls>=a);return [s1,Buffer.from(m.vram)]});
const nz=v[0][0].subarray(0x800,0x3800).filter(x=>x).length;console.log('bytes de imagem na VRAM com capa:',nz);
// a unica diferenca esperada e a linha '@tavinho.games', que saiu do alto da lista na versao 6
const difs=(a,b)=>{const L=new Set();let fora=0;for(let i=0;i<a.length;i++)if(a[i]!=b[i]){if(i>=0x3800&&i<0x3f00)L.add((i-0x3800)>>6);else fora++}return [[...L].join(),fora]};
for(const q of [0,1]){const [l,f]=difs(v[0][q],v[1][q]);ok(f==0&&(l==''||l=='2'),(q?'segundo jogo':'jogo com capa')+': imagem identica'+(l?', so mudou a linha '+l+' do texto':'')+(f?', '+f+' bytes de figura diferentes':''))}`);
