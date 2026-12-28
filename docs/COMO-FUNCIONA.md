# Como funciona

Explicação técnica da firmware **VS: 2.4**.

## A ideia

Depois que o jogo começa, a firmware sai de cena e só o jogo roda. Por isso os comandos vão **dentro do jogo**: ao gravar a ROM na flash, a firmware põe um trecho pequeno (o *hook*) num espaço vazio e desvia para ele a interrupção em `0x0038`, que roda a cada quadro. **O arquivo no cartão SD não muda.**

Em cada interrupção, o hook lê o controle 1 na porta `0xDC`. Se 1 e 2 não estão apertados juntos, ele executa as instruções originais que substituiu e segue para o jogo. Se estão, ele troca o banco de `0x4000` pelo banco 63 e chama a rotina que faz o trabalho.

O **banco 63** fica nos últimos 64 KB da metade da flash reservada ao jogo:

| Endereço | Rotina | O que faz |
|---|---|---|
| `0x4000` | `menu_rom` (256 bytes, sem sobra) | Olha a direção, pausa e volta ao menu |
| `0x5000` | `est_rom` (1.002 de 1.024 bytes) | Salva e carrega |
| fim do banco | `menu_fim` | Recebe os hooks que ficam entre `0x4000` e `0x7FFF` |

A firmware só regrava esse banco quando ele está diferente do que deveria estar.

## Pause e volta ao menu

### Os hooks

| Hook | Tamanho | Uso |
|---|---|---|
| `pause_novo` | 19 bytes | O principal: pause, volta ao menu e save state |
| `pause_hook` | 17 bytes | Só pausa: chama a rotina de pause do jogo (`0x0066`) |
| `pause_gela` | 35 bytes | Só pausa: congela jogos sem rotina de pause |

A cada um somam-se as instruções originais copiadas de `0x0038` e o `jp` de volta.

### `menu_rom`

1. `menu_teclas` olha a direção: baixo ou esquerda vão para `est_rom`; cima segue aqui.
2. `menu_segura` espera soltar os botões e conta o tempo (`MENU_TEMPO`, 5 segundos).
3. Se soltou antes, chama a rotina de pause do jogo ou congela, conforme o jogo.
4. Se completou os 5 segundos: corta o som, apaga a tela, espera soltar tudo, destrava os registradores do EverDrive e reinicia pela firmware. É a mesma sequência do fim da atualização (`bi_install_os`).

Antes de voltar ao jogo, ela devolve o banco de `0x4000`, os registradores e a pilha. O trecho final roda na pilha, porque o banco onde ela está sai de cena.

O byte 17 do hook, parte baixa do `call`, diz como tratar o jogo:

| `call` | Tratamento |
|---|---|
| `0x4003` | Chama o pause do jogo |
| `0x4002` | Congela |
| `0x4001` | Chama o pause, e o jogo troca o banco de `0x4000` |
| `0x4000` | Congela, e o jogo troca o banco de `0x4000` |

### Onde o hook entra

Nesta ordem (`_bi_pause_sector`):

1. Espaço vazio (`00` ou `FF`) entre `0x03` e `0xFF`.
2. Lugar conferido jogo a jogo, na `pause_lista`: texto do autor ou enchimento que o jogo não usa.
3. Fim do banco 0 (`0x3FFF`).
4. Antes do cabeçalho (`0x7FEF`), se o jogo não troca esse banco.

### Quando congela

- A rotina em `0x0066` começa com `ED` (só `retn`): o jogo ignora o botão de pause.
- O jogo está em `pause_congela`: o pause dele só acaba pelo botão do console.
- Impossible Mission e Pat Riley Basketball: mesmo caso, mas `menu_rom` reconhece os dois sozinha.

### Quando só pausa

A firmware usa os hooks antigos se a ROM passa de 960 KB, usa o mapper da Codemasters ou não tem espaço para o `pause_novo`. Esses jogos não têm volta ao menu nem save state.

## Save state

O estado vai comprimido para a memória com bateria do cartucho: de `0x8410` a `0xBFFF` no banco 1 e de `0xA000` a `0xBFFF` no banco 0. São cerca de 23 KB, então **só cabe um save**. A primeira metade do banco 0 fica livre para o save normal dos jogos.

### O problema

O save state guarda a memória do jogo, a memória de vídeo e a posição do processador. Faltam duas coisas que o Master System **só deixa escrever, nunca ler**:

- as **32 cores** da tela;
- os **ajustes de vídeo** (tela ligada, rolagem, borda, interrupção de linha).

Ao carregar, a firmware não tem de onde tirar esses valores. As cores ficam como estavam na tela no momento da carga:

- Se a tela atual e a tela salva usam as mesmas cores, parece que deu certo.
- Se usam cores diferentes, a imagem volta com as cores erradas.
- Se o jogo manda as cores de novo (ao pausar, trocar de fase ou piscar uma cor), tudo se conserta sozinho.

É por isso que o Rambo e o Rastan pareciam falhar em ciclos. Não é a quantidade de cargas que causa o erro, e sim quais cores estão na tela na hora de carregar.

### As fichas

Cada jogo ganha uma **ficha**, e a firmware procura essa ficha no cartão quando você abre o jogo. Existem quatro tipos:

| Tipo | Quando é usado | O que faz |
|---|---|---|
| **Ler a cópia** | O jogo já guarda as cores na memória dele | A ficha diz onde elas estão. O jogo não é alterado |
| **Remendo das cores** | O jogo não guarda as cores | Ao gravar o jogo na flash, a firmware troca as instruções que mandam cores por outras que mandam e também anotam, em um pedaço de memória que o jogo não usa |
| **Remendo dos ajustes** | O jogo já guarda as cores, mas não os ajustes, ou só há espaço para os ajustes | O mesmo, só para os ajustes de vídeo |
| **Só evitar o momento ruim** | Não há como guardar as cores | Diz em que trechos o jogo está desenhando, para não salvar ali |

O arquivo do jogo no cartão **não é modificado**. O remendo só existe na flash do EverDrive e some quando outro jogo é gravado.

### O arquivo `save-states.dat`

Fica em `SAVE/save-states.dat`. Sem ele, a firmware usa só a tabela interna, que cobre Sonic, Alex Kidd, Phantasy Star, Golden Axe e parecidos, como na `savestate4`.

- Blocos de 129 setores de 512 bytes: um setor de chaves e 128 setores de fichas.
- **Setor de chaves:** 128 entradas de 4 bytes. Cada uma tem duas somas de 16 bits, a dos bytes `0x0000-0x01FF` e a dos bytes `0x7E00-0x7FFF` do arquivo do jogo (0 na segunda se o jogo tiver menos de 32 KB). O começo do jogo entra porque é onde as cópias modificadas costumam mudar. Entrada vazia: `FF FF FF FF`.
- **Soma:** começa em 0; para cada byte, gira 1 bit para a esquerda e faz XOR com o byte.
- **Setor de ficha:**

| Bytes | Conteúdo |
|---|---|
| 1 | Onde começa a lista de remendos |
| 1 | Quantos setores do início do jogo os remendos alcançam (no mínimo 64) |
| variável | Perfil: `51`, posição da lista de trechos, endereço das cores do fundo, endereço das cores dos sprites, ajustes, `00`, trechos, `00`, valores iniciais |
| variável | Remendos: tamanho (o bit 7 é o bit 8 da posição), setor, posição, bytes. Termina em `00` |

- **Endereço das cores:** `C000-DFFF` é a própria cópia. `E000-FFFF` é um ponteiro para as cores (endereço real mais `2000`). `0000` quer dizer que não há.
- **Ajustes:** `80 + número` lê um endereço do jogo. `C0 + número` lê a cópia criada por remendo; se ela vale 0, o ajuste não é mexido.
- **Trechos:** soma do jogo (2 bytes), início (2 bytes) e tamanho em pares de bytes (1 byte).

O perfil é copiado para a memória com bateria do EverDrive, em `0x8300` do banco 1, quando o jogo é gravado.

### Cuidados que o gerador toma

- A cópia só vai para memória que o jogo não usou em nenhum dos testes, e nunca para `0xC000-0xC0FF`, que a firmware não limpa. Se depois o jogo ler essa memória, o remendo é descartado.
- O código novo só ocupa áreas vazias do jogo que nenhum teste leu nem executou. Trechos curtos de zeros no meio dos dados são recusados, porque podem ser gráficos de uma fase que o teste não alcançou.
- Um remendo é descartado se a cópia ficar diferente das cores reais, se o jogo reiniciar mais do que antes ou se os envios para o vídeo ficarem rápidos demais para o console.
- Versões do mesmo jogo com a mesma chave só recebem remendo se os bytes trocados forem iguais em todas. Se o remendo for reprovado em uma delas, sai de todas.
- O remendo nunca passa do fim do arquivo do jogo, porque a firmware só grava até ali.
- Depois de escolhido, cada remendo passa por um teste longo: cerca de 3 minutos de jogo sem salvar, ao lado do original.

### Onde está na firmware

- `os_msed.c`: `osFicha` procura o jogo em `save-states.dat`; `osPausePass` aplica os remendos junto com o comando de pause.
- `bios_msed.s`: `bi_ficha_busca`, `bi_ficha_setor` e `bi_ficha_perfil`; `est_perfil` lê primeiro a ficha do cartão e depois a tabela interna.
- `bios_msed.s`: `bi_est_remendo` é a correção de cores de Alex Kidd in Miracle World, que está na própria firmware e não usa ficha.
- `bios_msed.s`: `bi_start_game` zera a memória de `0xC100` a `0xDFEF` antes de iniciar o jogo. A cópia criada pelo remendo precisa começar em zero.

## Cheats

`osCheats`, em `os_msed.c`, procura o jogo em `SAVE/cheats-jogos.dat`, mostra a lista e guarda os marcados. Eles entram quando o jogo é gravado na flash. Há dois tipos:

- **Memória** (Action Replay): escreve um valor em um endereço a cada quadro. O código vai dentro do hook, antes das instruções originais. Cabem até 48 bytes por jogo, ou menos se o espaço livre do jogo for menor.
- **Troca de bytes** (Game Genie e `BUSCA`): muda o jogo na hora de gravar, como os remendos do save state. Não gasta tempo durante o jogo.

### O arquivo `cheats-jogos.dat`

Mesma divisão do `save-states.dat`: blocos de 129 setores, um de chaves e 128 de jogos, com as mesmas chaves. O setor de cada jogo tem:

| Bytes | Conteúdo |
|---|---|
| 1 | Quantos setores do início do jogo as trocas alcançam |
| 1 | Quantos bytes de código cabem no hook desse jogo |
| variável | Para cada cheat, até 18: `[ ] nome`, `00`, tamanho e código para o hook, tamanho e trocas. Termina em `00` |

O nome do arquivo tem mais de 8 letras de propósito: a firmware só acha nomes longos.

Para criar o arquivo, use `tools/cheats/cheats_dat.py`. Veja [CHEATS.md](CHEATS.md).

## Fim das pastas

`fat_load_dir`, em `fat.c`, lê os blocos da pasta até achar uma entrada `00` ou o marcador de fim de cadeia (`FAT_END_MIN`, `0x0FFFFFF8`). Até a 2.3 faltava a segunda condição. Em blocos de 4 KB, isso dava o erro 0xD3 em pastas com 128, 256 ou 384 entradas. Um nome longo ocupa várias entradas.

## Opções do menu

- Ficam em um byte da memória com bateria, `RomInfo.os_cfg` (o antigo `pause_cfg`): `A0`, mais `1` se o pause está desligado, mais `2` se o save state está desligado e mais `4` se a volta ao menu está **ligada**. O último é ao contrário para os valores `A4` a `A7` das versões 5 e 6 continuarem valendo. Qualquer outro valor quer dizer tudo ligado.
- `menu_monta`, em `bios_msed.s`, prepara o código do banco 63 e troca de 1 a 4 bytes para cada opção desligada. O banco só é regravado quando a opção muda.
- Com o save state desligado, `osFicha` não lê o cartão e o jogo não recebe remendo.
- Com o pause desligado e a volta ligada, a rotina segue o jogo quando os botões são soltos antes dos 5 segundos.
- Com as três ligadas e sem cheats, o que vai para a metade do jogo na flash é idêntico ao da 2.0.

## Arquivos do código

| Arquivo | O que tem |
|---|---|
| `Source/bios_msed.s` | Hooks, `menu_rom`, `est_rom`, listas de jogos e gravação na flash |
| `Source/os_msed.c` | Menus, opções, escolha do hook e leitura das fichas |
| `Source/fat.c` | Leitura do cartão |
| `Source/sys_sms.c` | Lista de jogos na tela |
| `Source/str.c`, `sys.c` | Só funções sem uso desligadas, para liberar espaço |
| `Source/Makefile` | `--max-allocs-per-node 30000`, para o código caber |
| `tools/pause_patch.py` | A regra de escolha do hook, em Python |
| `tools/cheats/` | As listas de cheats e o gerador do `cheats-jogos.dat` |
| `tools/edms_pause_checker.py` | A janela do EDMS-Pause, que usa `pause_patch.py` |

**`pause_lista` e `pause_congela` precisam ficar iguais a `LISTA` e `TRAVAM` em `pause_patch.py`.** Senão a ferramenta mostra um resultado e a firmware faz outro.

O número da versão (`VS: 2.4`) fica em `osAbout`, no `os_msed.c`.

## Compilar

SDCC 3.3.0 em `C:/SDCC`. Use o `Makefile` ou o `testes/compilar.sh`, que tem as mesmas opções. Leva cerca de 40 segundos.

- **Limite:** o segmento `_CODE` pode ter até 31.232 bytes (`0x7A00`). A 2.4 usa 31.134, então **sobram 98 bytes**. Se passar, o `makebin` avisa "size of the buffer is too small" e o arquivo sai com só 1 KB.
- **RAM:** `_DATA` usa 7.640 bytes. Sobram 536, divididos com a pilha.
- **Cada compilação sai um pouco diferente**, até no tamanho, mesmo sem mudar o código. Por isso, **publique exatamente o arquivo que foi testado** e repita os testes sempre que compilar.
- **Como a 2.4 foi montada:** para não mudar mais nada, a correção da pasta entrou direto no `fat_sms.asm` da 2.3, e o programa foi ligado de novo. Os `.asm`, `.rel` e `.map` em `Source/` são os que deram o arquivo publicado. Compilar os `.c` do zero dá um arquivo um pouco diferente, com 73 bytes livres, que também passou nos testes de pasta cheia.

## Cuidados

- O `pause_patch.py --gravar` cria cópias de ROM só com os hooks antigos, porque o banco 63 só existe no EverDrive.
- Rodar a firmware como se fosse um jogo não serve para testar: ela trava ao carregar outro jogo, porque apaga a área onde está rodando.
