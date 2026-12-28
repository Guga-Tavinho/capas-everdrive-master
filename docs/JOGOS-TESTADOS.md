# Jogos testados

## No console

Testes no Master System com o EverDrive. A coluna "Versão" diz em qual firmware foi o teste.

### Save state e opções do menu

| Jogo | Versão | Resultado |
|---|---|---|
| Alex Kidd in Miracle World (BR) e Sonic | savestate2 | Salva e carrega. As cores erravam depois de alguns loads |
| Alex Kidd in Miracle World (BR) | savestate3 | Só o pause abria. Corrigido na 4 |
| Rambo: First Blood Part 2 (UE) | savestate4 | Cores erradas a cada 3 loads. Corrigido na 5 |
| Rastan | savestate4 | Cores erradas a cada 7 loads. Corrigido na 5 |
| Teste geral, sem lista de jogos anotada | savestate5, 7 e 10 | Funcionou |

### Cheats e pasta cheia

| Jogo ou pasta | Versão | Resultado |
|---|---|---|
| Rastan e Alex Kidd | 2.2 | Cheats funcionaram. O load state estragava a imagem. Corrigido na 2.3 |
| Pasta com 128 entradas, exatamente cheia | 2.3 | Erro 0xD3. Corrigido na 2.4 |
| A mesma pasta | 2.4 | Abre normalmente |

### Pause e volta ao menu

| Jogo | Versão | Resultado |
|---|---|---|
| Alex Kidd in Miracle World (BR) | pause, 2, 3 e 5 | Pausa, despausa e volta ao menu |
| Sonic the Hedgehog | pause5 | Pausa, despausa e volta ao menu |
| Streets of Rage 2 | pause5 | Pausa, despausa e volta ao menu |
| Taz-Mania | pause2, 5 e 6 | Volta ao menu. **Na 6 passou a despausar pelo controle** |
| Ecco the Dolphin (Europe) | pause5 e 6 | Na 5 parecia travar ao pausar. **Corrigido na 6** |
| Ecco - The Tides of Time | pause2 e 3 | Na 2 só parava com os botões apertados. **Corrigido na 3** |
| OutRun (UE) | pause2 | Pausa e despausa |
| E-SWAT (Easy Version) | pause2 | Pausa e despausa |
| Aladdin (UE) | pause2 | Pausa e despausa |
| Ayrton Senna's Super Monaco GP II | pause2 | Pausa e despausa |
| Speedball 2 (UE) | pause2 | Pausa e despausa |
| Terminator 2 - The Arcade Game (UE) | pause2 | Pausa e despausa |
| Micro Machines (Europe) | pause2 e 3 | Pausa e despausa. O topo da tela pisca, com o pause ligado ou desligado |
| Mortal Kombat 3 (Brazil) | pause3 | Congela e volta |
| Miracle Warriors (UE) | pause3 | Congela e volta |
| Sítio do Picapau Amarelo (Brazil) | pause3 | Congela e volta |

### Ainda falta testar no console

- **After Burner:** a correção das cores ficou no limite no emulador. Procure sujeira na imagem que não existia antes.
- **Phantasy Star:** salvar pelo jogo, fazer um save state e conferir se o save do jogo continua lá.
- Save state em Taz-Mania, Mortal Kombat 3, Streets of Rage, Castle of Illusion, Altered Beast e Dick Tracy, que recebem correção.
- Pause em Dragon - The Bruce Lee Story e Super Space Invaders, no meio de uma fase.
- Pause nos outros jogos corrigidos na `pause6`: Arcade Smash Hits, Out Run Europa, Chuck Rock II, Impossible Mission, King's Quest, Joe Montana Football, Pat Riley Basketball, Yamato, Hustle Chummy e Bank Panic (SG-1000).
- Mortal Kombat 1 e 2, Alien 3, Zillion e Chuck Rock, que usam um lugar conferido jogo a jogo. Vale passar de algumas fases.

## No emulador

A tabela é da prova da versão 2.0. A 2.4 deu o mesmo resultado nos 508 jogos em que o save e o load foram repetidos.

São 695 jogos diferentes de Master System, SG-1000 e SC-3000. Entre os 1.531 arquivos do cartão há muitos repetidos.

| | Jogos | Arquivos |
|---|---|---|
| Pausam | 542 | 1.244 |
| Pausam, voltam ao menu e aceitam save state | 525 | 1.204 |
| Não aceitam save state | 170 | 327 |

Dos 525 que aceitam save state:

| Situação na prova de cargas | Jogos |
|---|---|
| Corrigido: errava na versão 4 e acertou tudo | 198 |
| Certo: já acertava tudo | 149 |
| Melhorou, mas ainda erra às vezes | 53 |
| Quase sempre certo (80% ou mais) | 25 |
| Ainda erra | 81 |
| O teste não conseguiu cargas suficientes | 19 |

As listas completas, jogo por jogo:

- [jogos-save-state.md](jogos-save-state.md) e [jogos-save-state.csv](jogos-save-state.csv): resultado do save state.
- [jogos-pause.csv](jogos-pause.csv): quais jogos pausam e voltam ao menu, e o motivo dos que não aceitam.

Os `.csv` abrem no Excel. O emulador não substitui o console: ele só chega ao começo dos jogos e não imita o hardware por completo.
