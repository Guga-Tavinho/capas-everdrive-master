// grava save-states.dat e confere que nenhuma chave se repete
const fs=require('fs');const A=require('./arquivo.js');const {L}=JSON.parse(fs.readFileSync('fichas.json'));const S=new Set(L.map(e=>e.k.join()));if(S.size!=L.length)throw Error('chave repetida');
L.sort((a,b)=>a.k[0]-b.k[0]||a.k[1]-b.k[1]);const d=A.arquivo(L);fs.writeFileSync(process.argv[2],d);let mb=0;for(const e of L){const s=A.setor(e.f);let n=512;while(n&&!s[n-1])n--;mb=Math.max(mb,n)}console.log(L.length,'fichas',d.length,'bytes; maior setor',mb);
