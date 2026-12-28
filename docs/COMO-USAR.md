# Pause, save state, volta ao menu e cheats

Firmware **VS: 2.4**. Os comandos funcionam no **controle 1**, com o jogo rodando:

| Comando | O que faz | Som |
|---|---|---|
| **Cima + 1 + 2**, toque rápido | Pausa. Repita para despausar | |
| **Cima + 1 + 2**, segurar 5 segundos | Volta ao menu do EverDrive | |
| **Baixo + 1 + 2**, segurar cerca de 1 segundo | Salva o jogo onde ele está | Bipe agudo |
| **Esquerda + 1 + 2**, segurar cerca de 1 segundo | Carrega o que foi salvo | Bipe médio |

Um **som grave** quer dizer que não deu para salvar ou carregar. O save anterior continua guardado. Espere um instante e tente de novo.

- O pause entra quando você **solta** os botões.
- Para voltar ao menu, segure até a **tela apagar** e solte.
- Ao salvar ou carregar, solte os botões depois do bipe. Ao carregar, a tela embaralha por um instante.

## Instalar

**Pelo EDMS Cover Tools 1.1:** escolha o cartão, abra **Instalar firmware** e clique em **Instalar no cartão**. Ele copia os três arquivos. Depois siga a partir do passo 4.

**À mão:**

1. Copie a pasta `SAVE` do cartão SD para o computador, por segurança.
2. Copie `save-states.dat` e `cheats-jogos.dat` para dentro da pasta `SAVE` do cartão. Se a pasta não existir, crie na raiz. **Não mude o nome dos arquivos.**
3. Copie o `MSOS.mso` para a raiz do cartão.
4. No menu do EverDrive, abra a firmware e escolha **Atualizar firmware**. Não desligue o console até o menu voltar.
5. **Carregue o jogo de novo pelo menu.** Os comandos são colocados no jogo na hora de carregar.

Para conferir: **Menu principal > Sobre**. No rodapé aparece `VS: 2.4`.

![Tela Sobre](imagens/sobre.png)

O `save-states.dat` não guarda os seus saves. Ele tem as correções de cada jogo. **Sem ele, muitos jogos voltam com as cores erradas** ao carregar um save state.

Para voltar a uma versão anterior, abra o `.mso` dela e atualize do mesmo jeito.

## Cheats

1. Na lista de jogos, aperte **1** em cima do jogo.
2. Desça até **Cheats** e aperte **1**.
3. Aperte **1** em cada cheat que quiser. O marcado fica com `[x]`.
4. Aperte **2** para voltar.
5. Escolha **Carregar e iniciar**.

![Lista de cheats](imagens/cheats.png)

- A escolha vale até você carregar um jogo de novo.
- **Sem espaco para mais:** não cabe mais nenhum naquele jogo. Desmarque um para trocar.
- **Nenhum para este jogo:** não há cheats para essa versão do jogo.
- **J1** e **J2** são os jogadores 1 e 2.

A lista de cada jogo está em [CHEATS.md](CHEATS.md).

## Opções

No menu principal (botão 2 na raiz do cartão):

![Menu principal](imagens/menu-principal.png)

| Opção | Ligada | Desligada |
|---|---|---|
| **Pause no controle** | Cima + 1 + 2 pausa | Não pausa |
| **Save State** | Baixo + 1 + 2 salva e esquerda + 1 + 2 carrega | Não faz nada, e o jogo é gravado sem as correções |
| **Voltar ao menu** | Segurar cima + 1 + 2 por 5 segundos volta ao menu | Não volta |

- São independentes e ficam guardadas com o console desligado.
- **A mudança vale no próximo jogo carregado pelo menu.**
- Com o pause desligado e a volta ligada, o jogo para enquanto você segura os botões. Se soltar antes dos 5 segundos, ele continua.
- Com as três desligadas e nenhum cheat marcado, o jogo é gravado sem nenhuma mudança.

## Saber se um jogo é compatível

Abra o `EDMS-Pause.exe` no computador com o cartão SD conectado. Ele só lê o cartão e mostra se cada jogo pausa e se volta ao menu. **Quem volta ao menu também aceita save state.**

Para saber se o save state volta certo, veja [jogos-save-state.md](jogos-save-state.md).

## Limites

**Save state**

- Guarda **um save só**, o último. Salvar em outro jogo apaga o anterior.
- Só carrega no mesmo jogo em que foi salvo.
- Usa a segunda metade da memória com bateria do cartucho. O save normal dos jogos fica na primeira metade.
- De 525 jogos testados no emulador, 81 ainda erram as cores ou a imagem com frequência. Os mais conhecidos são OutRun, Mortal Kombat 1 e Alex Kidd in Miracle World japonês.
- Só os jogos que têm ficha no `save-states.dat` recebem correção.
- A música pode ficar muda por um instante.
- Em Golden Axe, duas cores que piscam podem voltar em outro tom até o jogo atualizá-las.

**Pause e volta ao menu**

- **Nem todo jogo aceita.** O comando precisa de um espaço vazio dentro da ROM. Sem ele, o jogo roda normalmente, só que sem os comandos.
- **Alguns só pausam**, como Micro Machines, Jurassic Park e Sonic Blast.
- **Em alguns a tela só congela**, sem a tela de pausa do jogo, como Mortal Kombat 3, Ecco the Dolphin e Taz-Mania. Neles, despause pelo controle.
- **Voltar ao menu perde a partida**, a não ser que você faça um save state antes.
- **Se o jogo travar, o comando não responde.** Só desligando.
- **Game Gear:** a firmware não altera jogos `.gg`.
- **Sega BASIC Level 2** não abre com os comandos ligados. Desligue as três opções antes.

**Cheats**

- São de 335 jogos. O jogo é reconhecido pelo conteúdo, então uma tradução ou cópia modificada pode não ter lista.
- Foram testados com partidas ao acaso no emulador. Isso não mostra se um cheat se comporta bem até o fim do jogo.
- **Monopoly** confere o próprio conteúdo e trava com qualquer mudança. Por isso não tem cheats.
