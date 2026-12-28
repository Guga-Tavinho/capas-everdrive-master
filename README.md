# Firmware de capas para EverDrive de Master System

Firmware modificada para o EverDrive de Master System. Ela mostra a **capa do jogo no menu do cartucho** e, desde a versão 2.4, também tem **pause pelo controle, save state, volta ao menu e cheats**.

| Capas | Cheats | Comandos |
|---|---|---|
| ![Lista de jogos com capa](docs/imagens/capa.png) | ![Lista de cheats](docs/imagens/cheats.png) | ![Tela Sobre](docs/imagens/sobre.png) |

Junto vem o **EDMS Cover Tools**, um programa para Windows que instala a firmware no cartão SD, encontra as capas dos seus jogos e grava tudo no cartão.

## O que você precisa

- Um EverDrive de Master System (original Krikzz ou chinês) com cartão SD.
- Um PC com Windows 10 ou 11 (64 bits). A internet só é necessária para as capas online e para buscar versões novas da firmware.

## Download

- **EDMS Cover Tools:** baixe o `EDMS-Cover-Tools.exe` nas [releases](https://github.com/Guga-Tavinho/capas-everdrive-master/releases/latest). Não precisa instalar, é só abrir. O programa está em português, inglês e espanhol.
- **Firmware:** o próprio EDMS Cover Tools instala a versão mais recente. Se preferir fazer à mão, baixe `MSOS.mso`, `save-states.dat` e `cheats-jogos.dat` da release de firmware mais recente, nas [releases](https://github.com/Guga-Tavinho/capas-everdrive-master/releases), e siga o [guia](docs/COMO-USAR.md#instalar).
- **EDMS-Pause** (opcional): lê o cartão e mostra quais jogos aceitam os comandos. Está na release da firmware.

Como o `.exe` não é assinado, o Windows pode mostrar o aviso do SmartScreen. Clique em **Mais informações → Executar assim mesmo**.

## Como usar

### 1. Instalar a firmware

1. Coloque o cartão SD do EverDrive no PC e abra o **EDMS Cover Tools**. No topo da janela, escolha o cartão.
2. Em **Instalar firmware**, clique em **Instalar no cartão**. O programa copia o `MSOS.mso` para a raiz do SD, e o `save-states.dat` e o `cheats-jogos.dat` para a pasta `SAVE`. Os saves dos seus jogos não são alterados.
3. Coloque o SD no EverDrive, ligue o Master System, abra o arquivo `MSOS.mso` no menu e escolha atualizar o sistema.

Só é preciso repetir quando sair uma versão nova. Para adicionar ou trocar capas, não é preciso atualizar a firmware de novo.

O EDMS Cover Tools 1.0 copia só o `MSOS.mso`. Para a firmware 2.4, use o 1.1 ou mais novo.

### 2. Colocar as capas

1. Em **Meus jogos**, aparecem os jogos do cartão e quais já têm capa.
2. Para buscar as capas, use uma destas opções:
   - **Buscar capas online:** baixa as capas da pasta [`covers`](covers) deste repositório, com cerca de 700 capas de Master System e SG-1000.
   - **Buscar capas localmente:** usa imagens de uma pasta do seu computador (PNG, JPG ou `.cov`), pelo nome do jogo.
   - **Escolher capa…** ou **Buscar online…:** escolhe a capa de um jogo só. Em **Ajustar recorte…** dá para mudar o enquadramento.
3. Em **Gravar no cartão**, clique em **Gravar capas no cartão**. Só o que mudou é gravado.
4. Coloque o SD no EverDrive e navegue pelos jogos.

A prévia mostra a capa já convertida para o Master System, dentro do menu do EverDrive, antes de gravar.

### 3. Organizar jogos em pastas

O EverDrive tem limites **por pasta** (veja abaixo). Se você tem muitos jogos numa pasta só, use **Organizar jogos…**, no fim da página **Gravar no cartão**:

1. Escolha a pasta.
2. Escolha como separar:
   - **Uma pasta por letra:** `0-9`, `A`, `B`, `C`…
   - **Uma pasta a cada duas letras:** `0-9`, `A-B`, `C-D`, `E-F`…
3. Confira a prévia, com quantos jogos cada subpasta vai ter, e clique em **Organizar**.

Cada jogo vai para a sua subpasta junto com a capa. Jogos que começam com número ou símbolo vão para `0-9`. Nada é apagado, e a lista do que foi movido fica na pasta de relatórios.

Se alguma pasta passaria do limite, o programa **não grava** e mostra o que precisa ser corrigido antes.

### 4. Deixar os jogos em ordem alfabética

O EverDrive mostra os arquivos na ordem em que foram gravados no cartão, e não em ordem alfabética. Por isso, em **Gravar no cartão**, a opção **Deixar jogos em ordem alfabética no cartão** já vem marcada. Ao gravar as capas ou organizar os jogos, o programa também põe em ordem as pastas que estiverem fora de ordem, sem precisar do FatSorter. Se não quiser, é só desmarcar.

- Fica assim: primeiro as pastas, depois os jogos, de A a Z.
- Os arquivos só mudam de lugar dentro do cartão. Nada é apagado nem copiado, e leva poucos segundos.
- A tabela de pastas mostra **Fora de ordem alfabética** nas pastas que precisam ser ordenadas. Se não houver capas para gravar, o programa pergunta se quer só pôr em ordem.
- Funciona em cartões **FAT32** (ou FAT16), que é o formato que o EverDrive usa.
- Se o cartão for retirado no meio, na próxima vez que você abrir o cartão o programa avisa e devolve os arquivos para o lugar.

## Comandos durante o jogo

No **controle 1**:

| Comando | O que faz |
|---|---|
| **Cima + 1 + 2** | Pausa e despausa |
| **Cima + 1 + 2** por 5 segundos | Volta ao menu do EverDrive |
| **Baixo + 1 + 2** por 1 segundo | Save state |
| **Esquerda + 1 + 2** por 1 segundo | Load state |

- Os comandos valem para jogos carregados pelo menu depois da atualização.
- **Cheats:** aperte **1** no jogo, na lista, abra **Cheats**, marque os que quiser e volte para **Carregar e iniciar**. São 335 jogos, na [lista de cheats](docs/CHEATS.md).
- No menu principal dá para desligar o pause, o save state e a volta ao menu.
- Só cabe **um save state** por vez. O save normal dos jogos continua separado.
- Nem todo jogo aceita os comandos, e em alguns o load state volta com cores erradas. Veja os [limites](docs/COMO-USAR.md#limites) e a [situação de cada jogo](docs/jogos-save-state.md).

## Limites do EverDrive

Por causa do hardware do Master System e do EverDrive:

- Cada **pasta** mostra no máximo **128 capas**.
- Cada **pasta** é lida até **512 itens** (jogos, capas e subpastas juntos).
- Com até **54 jogos por pasta**, a navegação fica mais rápida.
- Há um pequeno atraso ao abrir uma pasta, porque o sistema procura as capas dos jogos.

A página **Gravar no cartão** mostra cada pasta do cartão com as capas e itens que ela vai ter, e avisa quando alguma passa do limite.

## Bom saber

- A capa de `Jogo.sms` é o arquivo `Jogo.cov`, na mesma pasta da ROM. Funciona com ROMs `.sms`, `.sg`, `.sc` e `.gg`.
- Na tela, a capa tem 112x144 pixels e 16 cores. O programa faz a conversão sozinho.
- ROMs com nome curto do DOS, como `SONIC.SMS`, não mostram capa. O programa avisa e corrige o nome (`Sonic.sms`) com **Corrigir todos os nomes**.
- O programa também grava a capa de um jogo só, apaga capas sem jogo, apaga todas as capas do cartão (com cópia de segurança) e exporta a lista de jogos sem capa.
- As capas que você escolhe ficam guardadas no PC, em `%LOCALAPPDATA%\EDMS-Cover-Tools`.

## Recursos da firmware

- Exibição de capas (box art) dos jogos.
- Pause, save state, load state e volta ao menu pelo controle.
- Cheats para 335 jogos.
- Tradução de todo o EverDrive para PT-BR.
- Compatível com o EverDrive de Master System chinês ou original Krikzz.

## Documentação

- [Como usar](docs/COMO-USAR.md): instalação, comandos, cheats, opções e limites.
- [Cheats](docs/CHEATS.md): a lista por jogo, de onde vieram e como acrescentar.
- [Jogos testados](docs/JOGOS-TESTADOS.md) e [histórico das versões](docs/HISTORICO.md).
- [Como funciona](docs/COMO-FUNCIONA.md): explicação técnica, formato dos arquivos e compilação.
- [Testes](docs/TESTES.md): o que foi testado e como repetir.

# Sobre o Projeto

A ideia deste projeto nasceu após acompanhar o trabalho do Ludufre, que conseguiu implementar a exibição de capas no EverDrive de SNES. Como o Master System é meu console favorito e gosto muito de navegar pela biblioteca de jogos através do EverDrive, surgiu a vontade de trazer uma funcionalidade semelhante para a plataforma.

Inicialmente, existia uma grande preocupação em não danificar o cartucho durante o desenvolvimento. Por isso, todos os testes foram realizados executando versões experimentais do firmware como se fossem jogos comuns, sem gravar nada permanentemente na memória ROM do EverDrive. Somente após extensivos testes e validações a modificação foi finalmente incorporada ao sistema.

Durante o desenvolvimento, diversas limitações de hardware precisaram ser superadas. O Master System possui recursos bastante restritos, especialmente em relação à quantidade de memória disponível e ao número de cores que podem ser exibidas simultaneamente. Para viabilizar o suporte às capas, foi necessário redesenhar parte da interface gráfica do sistema, otimizando o uso de tiles e preservando o máximo possível dos recursos gráficos para a exibição das imagens.

# Créditos

Firmware de capas e ferramenta por: **Tavinho Games**

- Instagram: https://www.instagram.com/tavinho.games

Cheats:

- [libretro-database](https://github.com/libretro/libretro-database), com licença [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br)
- [SMS Power!](https://www.smspower.org/Cheats) e os autores de cada código

# Agradecimentos

### thalescamara
- YouTube: https://www.youtube.com/@thalescamara

### Ludufre
