# Save state: testes e gerador das fichas

Estes programas criaram o `save-states.dat`. São ferramentas de trabalho, com nomes curtos e pouca documentação. Rode tudo dentro desta pasta, com as ROMs em `../sd/roms/` (veja o [LEIA-ME](../LEIA-ME.md) dos testes).

## Refazer o arquivo, sem ROMs

```
node junta_dat.js save-states.dat
```

Lê o `fichas.json` e grava o mesmo arquivo que está em `Firmware/SAVE/`, byte a byte.

## Testar uma firmware nova

Primeiro grave o `save-states.dat` com o comando acima, copie a firmware para `../novo.SMS` e crie uma pasta `val`. Os dois primeiros números são a parte e o total de partes, para rodar em paralelo (`0 10` até `9 10`).

| Comando | O que confere |
|---|---|
| `node opcoes.js 0 10 'Rastan'` | As oito combinações das opções em jogos de verdade, salvando e carregando. O último texto escolhe os jogos pelo nome |
| `FW=../novo.SMS node e2etudo.js 0 10 save-states.dat saida` | A firmware grava cada jogo com ficha exatamente como foi testado. O resultado vai para `val/` |
| `node confere_pause.js 0 10 saida_0.json` | O pause entra no mesmo lugar que a regra do EDMS-Pause, em todos os jogos. O `dif` só é diferente de zero nas 6 versões de Alex Kidd in Miracle World, que recebem uma correção de cores da própria firmware (e, na cópia `[pause]`, a troca do pause antigo pelo novo) |

O `opcoes.js` compara com `../v5.SMS`. No Golden Axe europeu aparecem 4 falhas de cor (`27.28`): são duas cores que piscam, um limite conhecido.

| `node par_t.js 0 10 saida` | Save e load com a firmware de verdade, ao lado da 2.0 (`../v10.SMS`). O resultado vai para `par_saida_0.json`. Rode sempre que mudar algo no `est_rom` |

Copie também o `cheats-jogos.dat` de `Firmware/SAVE/` para esta pasta e use estes para os cheats:

| Comando | O que confere |
|---|---|
| `node cheats_t.js 0 10 'Rastan'` | A lista na tela, marcar e desmarcar, a gravação byte a byte e o jogo andando |
| `node lote_t.js 0 10 saida` | Cada grupo de cheats em todos os jogos |
| `node ritmo_t.js 0 10`, `parado_t.js`, `dois_t.js`, `borda_t.js` | O ritmo do jogo, as telas da abertura e os casos de limite |
| `node estado_t.js 0 10 saida` | Save e load com e sem cheats |

## Criar fichas para jogos novos

Esta foi a ordem usada. Crie antes as pastas `tr`, `meio` e `val`.

1. `node analisa.js w W segundos semente saida` e `node meio.js w W quadros semente saida`: jogam cada jogo e anotam quem manda as cores, que memória ele usa e em que pontos está desenhando. Gravam em `tr/` e `meio/`. Rode mais de uma vez, com sementes diferentes.
2. `NOVO=1 node validar.js w W segundos semente rastros saida`: monta as fichas possíveis de cada jogo (com o `gerar.js`) e testa cada uma. Grava em `val/`.
3. `node monta2.js saidas`: escolhe a melhor ficha de cada jogo e grava `fichas.json`.
4. `node junta_dat.js save-states.dat` e `node colide.js`: grava o arquivo e procura jogos que se confundem.
5. `node final2.js`, `node saude2.js` e `node e2etudo.js`: prova de cargas, jogo longo e gravação pela firmware. Reprovados voltam ao passo 3.

O ciclo completo para 525 jogos levou horas, com 10 processos. O formato do arquivo está em [COMO-FUNCIONA.md](../../docs/COMO-FUNCIONA.md).

## Arquivos

| Arquivo | O que é |
|---|---|
| `fichas.json` | As 262 fichas escolhidas, para 319 versões de jogos |
| `banco63_v4.bin`, `banco63_v5.bin` | O banco 63 que a firmware grava nas versões 4 e 5. Não têm nada de jogos |
| `nucleo.js`, `base.js` | Emulador rápido e funções comuns |
| `provar.js` | Prova de salvar e carregar |
| `grava5.js` | Passa um jogo pela firmware de verdade |
