# Firmware VS: 2.4

Agora dá para pausar, salvar, carregar e voltar ao menu do EverDrive **pelo controle**, sem levantar até o console. E dá para ligar **cheats** pelo menu.

| Comando (controle 1) | O que faz |
|---|---|
| **Cima + 1 + 2** | Pausa e despausa |
| **Cima + 1 + 2** por 5 segundos | Volta ao menu do EverDrive |
| **Baixo + 1 + 2** por 1 segundo | Save state |
| **Esquerda + 1 + 2** por 1 segundo | Load state |

**Novidades desde a versão 1.0**

- Pause pelo controle.
- Save state e load state, com um save por vez.
- Volta ao menu sem desligar o console.
- Cheats para 335 jogos: aperte 1 no jogo, na lista, e abra **Cheats**.
- Cada função pode ser ligada e desligada no menu principal.
- Tela Sobre com todos os comandos.
- Corrigido o erro **0xD3** ao abrir uma pasta com a lista de arquivos exatamente cheia.

**Como instalar**

O jeito mais fácil é pelo **EDMS Cover Tools 1.1**, que copia os três arquivos para o lugar certo. À mão:

1. Faça uma cópia da pasta `SAVE` do cartão SD.
2. Copie `save-states.dat` e `cheats-jogos.dat` para dentro da pasta `SAVE` do cartão. Se ela não existir, crie na raiz.
3. Copie `MSOS.mso` para a raiz do cartão, abra pelo EverDrive e escolha atualizar.
4. Carregue o jogo de novo pelo menu.

Sem o `save-states.dat`, muitos jogos voltam com as cores erradas no load state. Sem o `cheats-jogos.dat`, a tela de cheats fica vazia. O EDMS Cover Tools 1.0 copia só o `MSOS.mso`: use o 1.1.

**Bom saber**

- Nem todo jogo aceita os comandos. Quem não aceita roda normalmente. O `EDMS-Pause.exe` lê o cartão e mostra quais aceitam.
- Em alguns jogos o load state ainda volta com cores erradas, como OutRun e Mortal Kombat 1.
- Nem todos os cheats foram conferidos até o fim do jogo.
- Jogos de Game Gear não são alterados.

**Créditos dos cheats:** [libretro-database](https://github.com/libretro/libretro-database) (licença CC BY-SA 4.0) e [SMS Power!](https://www.smspower.org/Cheats). Detalhes em [CHEATS.md](https://github.com/Guga-Tavinho/capas-everdrive-master/blob/main/docs/CHEATS.md).
