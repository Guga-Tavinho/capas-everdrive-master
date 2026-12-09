# Firmware de capas para EverDrive de Master System

Firmware modificada para o EverDrive de Master System que mostra a **capa do jogo no menu do cartucho**. Ao passar o cursor sobre uma ROM, a capa aparece ao lado da lista.

Junto vem o **EDMS Cover Tools**, um programa para Windows que instala a firmware no cartão SD, encontra as capas dos seus jogos e grava tudo no cartão.

## O que você precisa

- Um EverDrive de Master System (original Krikzz ou chinês) com cartão SD.
- Um PC com Windows 10 ou 11 (64 bits). A internet só é necessária para baixar a firmware e as capas online.

## Download

- **EDMS Cover Tools:** baixe o `EDMS-Cover-Tools.exe` nas [releases](https://github.com/Guga-Tavinho/capas-everdrive-master/releases/latest). Não precisa instalar, é só abrir. O programa está em português, inglês e espanhol.
- **Firmware:** o próprio EDMS Cover Tools baixa e instala a versão mais recente. Se preferir fazer à mão, baixe o `MSOS.mso` da release de firmware mais recente, nas [releases](https://github.com/Guga-Tavinho/capas-everdrive-master/releases).

Como o `.exe` não é assinado, o Windows pode mostrar o aviso do SmartScreen. Clique em **Mais informações → Executar assim mesmo**.

## Como usar

### 1. Instalar a firmware

1. Coloque o cartão SD do EverDrive no PC e abra o **EDMS Cover Tools**. No topo da janela, escolha o cartão.
2. Em **Instalar firmware**, clique em **Instalar no cartão**. O programa baixa o `MSOS.mso` da release mais recente e copia para a raiz do SD.
3. Coloque o SD no EverDrive, ligue o Master System, abra o arquivo `MSOS.mso` no menu e escolha atualizar o sistema.

Só é preciso fazer isso uma vez. Para adicionar ou trocar capas depois, não é preciso atualizar a firmware de novo.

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
- Tradução de todo o EverDrive para PT-BR.
- Compatível com o EverDrive de Master System chinês ou original Krikzz.

# Sobre o Projeto

A ideia deste projeto nasceu após acompanhar o trabalho do Ludufre, que conseguiu implementar a exibição de capas no EverDrive de SNES. Como o Master System é meu console favorito e gosto muito de navegar pela biblioteca de jogos através do EverDrive, surgiu a vontade de trazer uma funcionalidade semelhante para a plataforma.

Inicialmente, existia uma grande preocupação em não danificar o cartucho durante o desenvolvimento. Por isso, todos os testes foram realizados executando versões experimentais do firmware como se fossem jogos comuns, sem gravar nada permanentemente na memória ROM do EverDrive. Somente após extensivos testes e validações a modificação foi finalmente incorporada ao sistema.

Durante o desenvolvimento, diversas limitações de hardware precisaram ser superadas. O Master System possui recursos bastante restritos, especialmente em relação à quantidade de memória disponível e ao número de cores que podem ser exibidas simultaneamente. Para viabilizar o suporte às capas, foi necessário redesenhar parte da interface gráfica do sistema, otimizando o uso de tiles e preservando o máximo possível dos recursos gráficos para a exibição das imagens.

# Tutoriais ilustrados

Os tutoriais abaixo mostram o jeito manual, sem o EDMS Cover Tools. O FatSorter continua neste repositório, mas não é mais necessário: o programa já deixa os jogos em ordem alfabética.

### Atualização da firmware e inclusão das capas

<img width="1408" height="768" alt="Tutorial" src="https://github.com/user-attachments/assets/8c1bdbc5-1952-4306-8fe5-fcb948467a16" />

### Conversor de capas antigo

<img width="1408" height="768" alt="Tutorial" src="https://github.com/user-attachments/assets/392dace8-8362-4f09-8b35-6f8e12d88e6a" />

### FatSorter

<img width="1408" height="768" alt="Tutorial" src="https://github.com/user-attachments/assets/10adbaec-d93a-42e1-b9e6-736b1e540342" />

# Créditos

Firmware de capas e ferramenta por: **Tavinho Games**

- Instagram: https://www.instagram.com/tavinho.games

# Agradecimentos

### thalescamara
- YouTube: https://www.youtube.com/@thalescamara

### Ludufre
