# Histórico

## Versão atual

**VS: 2.4**, confirmada no console em 28/12/2026.

## Cheats e pasta cheia

| Versão | O que mudou | No console |
|---|---|---|
| 2.1 | Opção **Cheats** no menu de arquivos, com 23 jogos | |
| 2.2 | Lista completa, com até 18 cheats por jogo | Os cheats funcionaram, mas o load state voltava com a imagem estragada |
| 2.3 | Corrige o load state | Funcionou |
| 2.3, com outro `cheats-jogos.dat` | Passa para 335 jogos | |
| 2.4 | Corrige o erro 0xD3 em pasta exatamente cheia | **Funcionou** |

A versão publicada antes desta era a 1.0, só com as capas. As outras foram versões de teste. As linhas vazias são versões sem resultado anotado.

## Save state e menus

| Versão | O que mudou | No console |
|---|---|---|
| `savestate1` | Primeiro protótipo: salva e carrega em Sonic, Phantasy Star, Alex Kidd e Golden Axe | |
| `savestate2` | Comandos passam a ser baixo + 1 + 2 e esquerda + 1 + 2 | Funcionou, mas as cores erravam depois de alguns loads |
| `savestate3` | Corrige Sonic 1 e Golden Axe. Não salva enquanto a tela está sendo montada | No Alex Kidd só o pause abria |
| `savestate4` | Aceita a cópia do jogo que já vinha com o pause antigo. Corrige as cores do Alex Kidd | Rambo e Rastan voltavam com cores erradas, em ciclos |
| `savestate5` | **Solução geral:** lê do cartão uma ficha para cada jogo (`save-states.dat`) | Funcionou |
| `savestate6` | Opção para ligar e desligar o Save State. "Pause no controle". Tela Sobre nova | |
| `savestate7` | Voltar ao menu vira uma opção separada do pause | Funcionou |
| `savestate8` | Comando de reiniciar na tela Sobre | |
| `savestate9` | Comandos da tela Sobre no padrão `1 + 2` | |
| `savestate10` (2.0) | Sai a página "Informacoes do dispositivo". Rodapé mostra `VS: 2.0` | **Funcionou** |

As linhas vazias são versões sem resultado anotado. Cada uma foi trocada pela seguinte.

## Pause e volta ao menu

A contagem é de arquivos do mesmo cartão, com 1.531 jogos.

| Versão | O que mudou | Pausam |
|---|---|---|
| `pause` | Primeiro pause com cima + 1 + 2 e a opção no menu principal | 798 |
| `pause2` | Reconhece mais inícios de jogo | 1.092 |
| `pause3` | Congela jogos sem pause próprio, como Mortal Kombat 3 | 1.092 |
| `pause4` | Usa lugares conferidos jogo a jogo em ROMs sem espaço, como Sonic | 1.239 |
| `pause5` | Volta ao menu segurando 5 segundos | 1.244 |
| `pause6` | Congela 14 jogos em que o pause só acabava pelo botão do console, como Ecco the Dolphin | 1.244 |

## Problemas encontrados e corrigidos

**Pasta com erro 0xD3**

- A firmware só parava de ler uma pasta ao achar uma entrada vazia. Quando a lista de arquivos enchia exatamente os blocos dela, essa entrada não existia, e a leitura seguia para fora do cartão. Agora ela para também no fim do último bloco.

**Cheats**

- **O load state estragava a imagem** nas versões 2.1 e 2.2, com ou sem cheat.
- **Altered Beast travava** com cheats de memória na abertura, que conta linhas da tela. Nele só entram os que trocam bytes do jogo.

**Save state**

- **Cores erradas ao carregar:** o Master System não deixa ler as cores da tela. A ficha de cada jogo diz onde elas estão, ou faz o jogo passar a guardá-las.
- **Sonic 1 reiniciava** ao carregar um save feito com a tela escurecendo.
- **Altered Beast parava** na primeira tela com o primeiro remendo escolhido. Foi trocado por outro.
- **Restos na memória** ao iniciar o jogo podiam estragar os ajustes de vídeo. A firmware agora limpa essa área.
- **Cópias modificadas** eram confundidas com o jogo original. A identificação mudou para separar as duas.

**Pause e volta ao menu**

- **Alex Kidd não era aceito:** não há espaço no começo da ROM. A firmware passou a procurar em outros lugares.
- **Imagem do Out Run estragada:** o comando gastava tempo demais em cada quadro.
- **Chuck Rock 2 e Trivial Pursuit travavam** com o botão do console apertado durante o congelamento.
- **The Castle não abria**, porque limpa a memória até o fim. A firmware não mexe mais nele.
- **Ecco the Dolphin parecia travar ao pausar**, junto com outros 13 jogos com o mesmo defeito.
