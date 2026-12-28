# Cheats

O arquivo `cheats-jogos.dat` tem **1.747 cheats de 335 jogos**, em 406 versões. Como usar está em [COMO-USAR.md](COMO-USAR.md#cheats).

## De onde vieram

- **[libretro-database](https://github.com/libretro/libretro-database)**, pasta `cht`: a maior parte. A licença é [Creative Commons Atribuição-CompartilhaIgual 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br) (CC BY-SA 4.0). Mudanças: nomes traduzidos, códigos separados por dígito juntados em um cheat só, e retirados os que precisam ser preenchidos ou desligados no meio do jogo. O `cheats-libretro.txt` segue a mesma licença.
- **[SMS Power!](https://www.smspower.org/Cheats)**: os códigos de `cheats.txt` e parte dos de `cheats-extras.txt`. O crédito é da comunidade do SMS Power! e dos autores de cada código. Eles não estão sob a licença acima.
- **Feitos neste projeto**: as linhas `BUSCA`, que trocam a instrução do jogo que desconta a vida, a energia ou o tempo.

## Colocar mais cheats

1. Abra `tools/cheats/cheats.txt` e acrescente o jogo e os códigos. As regras estão no começo do arquivo.
2. Rode, com o Python instalado, trocando as pastas pelas suas:

```
python tools/cheats/cheats_dat.py PASTA_DAS_ROMS --fichas Firmware/SAVE/save-states.dat --saida cheats-jogos.dat
```

3. Copie o `cheats-jogos.dat` novo para a pasta `SAVE` do cartão.

A ordem na tela é: `cheats.txt`, depois `cheats-libretro.txt`, depois `cheats-extras.txt`. O arquivo só recebe os jogos que estão na pasta das ROMs.

## Lista por jogo

São 335 jogos. Alguns aparecem com mais de um nome, e em algumas versões do mesmo jogo a lista é menor.

| Jogo | Cheats |
|---|---|
| 20 em 1 | Tempo parado (10 jogos) |
| Action Fighter | Tempo infinito, Todas as letras |
| Addams Family, The | Vidas infinitas, Energia infinita, Feioso salvo, Guarda-chuva ativo, Morticia salva, Ter a chave da arvore, Ter a chave da casa, Ter a neblina, Ter guarda-chuva, Ter o balde, Ter o osso, Ter o ovo azul, Ter o snorkel, Tropeco salvo, Vovo salva |
| Aerial Assault | Bombas infinitas, Avioes infinitos, Ter bomba, Ter campo de forca, Ter velocidade maxima, Tiro infinito |
| After Burner | Vidas infinitas, Invencivel, Imune a misseis |
| Air Rescue | Vidas infinitas, Invencivel, Tempo infinito, Continues infinitos |
| Akai Koudan Zillion | Energia infinita, Continues infinitos, Cartoes infinitos |
| Aladdin | Energia infinita, Invencivel, Pedras infinitas, Sempre com a chave |
| Aleste | Vidas infinitas, Invencivel, Especial infinito, Especial nao diminui, Especial no maximo, Municao infinita, Arma no maximo, Mantem a arma, Sempre vem melhorias |
| Alex Kidd - High-Tech World | Invencivel, Tempo infinito, Escolher fase, Tempo sempre baixo, Ter a asa-delta, Ter a borracha, Ter a chave, Ter a escada, Ter manto, Ter o lapis, Ter o restaurador |
| Alex Kidd - The Lost Stars | Energia infinita, Tiros infinitos |
| Alex Kidd BMX Trial | Energia infinita, Tempo infinito, Jato infinito |
| Alex Kidd in High Tech World | Invencivel, Tempo infinito, Escolher fase, Tempo sempre baixo, Ter a asa-delta, Ter a borracha, Ter a chave, Ter a escada, Ter manto, Ter o lapis, Ter o restaurador |
| Alex Kidd in Miracle World | Vidas infinitas, Dinheiro infinito, Bracelete de poder, Capsula A, Capsula B, Po de teletransporte, Bengala voadora, Bola de telepatia, Comecar de lancha, Comecar de moto, Comecar no peticoptero, Ter carta para Nibana, Ter medalhao da lua, Ter pedra Hirotta, Comecar com 99 vidas, Comecar com dinheiro, Invencivel, Invencivel apos morrer, Mata com um golpe, Comecar com 1000000 pts |
| Alex Kidd in Shinobi World | Vidas infinitas, Energia infinita, Invencivel, Espada forte, Flechas, Invencivel apos um golpe, Pula no ar, Pulo alto, Mata o chefe num golpe, Espada automatica |
| ALF | Comecar com 99 vidas |
| Alien 3 | Vidas infinitas, Invencivel, Energia infinita |
| Alien Storm | Vidas infinitas, Energia infinita, Creditos infinitos, Armas infinitas, Menu secreto, Pular fase |
| Alien Syndrome | Vidas infinitas, Invencivel, Mantem arma de fogo, Tempo infinito |
| Altered Beast | Vidas infinitas, Energia infinita, Invencivel, Comecar com mais energia |
| American Baseball | Rival nao pontua |
| American Pro Football | Tempo infinito |
| Ancient Ys Vanished Omen | Energia infinita, HP infinito, Dinheiro infinito, Defesa maxima, Experiencia maxima, Forca maxima |
| Anmitsu Hime | Tempo sempre baixo |
| Arcade Smash Hits | Misseis - M. Command, Vidas - Breakout, Vidas - Centipede |
| Argos no Juujiken | Vidas infinitas, Invencivel, Invencivel sem acabar, Tempo infinito, Tempo parado, Comecar com 6 vidas |
| Ariel - The Little Mermaid | Vidas infinitas, Invencivel |
| Ashura | Vidas infinitas, Invencivel, Bombas infinitas J1, Flechas infinitas, Vidas infinitas J2, Bombas infinitas J2 |
| Assault City | Invencivel, Energia infinita |
| Assault City - Light Phaser Version | Energia infinita |
| Assault City - Pad Version | Invencivel, Energia infinita |
| Asterix | Vidas infinitas, Invencivel, Invencivel (piscando), Energia infinita, Tempo infinito, Tempo parado, Pula no ar, Pulo alto, Escolher fase, Comecar com bombas, Comecar com tempo 999, Sempre fase bonus, Ter a chave, Ter as pedras, Ter o cimento |
| Asterix and the Great Rescue | Vidas infinitas, Invencivel, Energia infinita, Continues infinitos, Poder maximo |
| Asterix and the Secret Mission | Vidas infinitas, Invencivel, Energia infinita |
| Astro Flash | Vidas infinitas |
| Astro Warrior | Vidas infinitas, Invencivel, Tempo infinito, Tempo parado, Ter laser, Ter tiro multiplo, Vidas - Astro Warrior, Vidas - Pit Pot, Vidas infinitas J2 |
| Astro Warrior & Pit Pot | Vidas infinitas, Invencivel, Vidas - Pit Pot, Vidas infinitas J2 |
| Ayrton Senna's Super Monaco GP II | Invencivel, Sempre em primeiro, Sempre em 6a marcha, Tempo da volta parado |
| Aztec Adventure - The Golden Road to Paradise | Vidas infinitas, Energia infinita, Especial infinito, Dinheiro infinito, Bolas de ferro infinitas, Lancas infinitas |
| Back to the Future 2 | Vidas infinitas, Energia infinita, Comecar com 10 vidas |
| Back to the Future Part II | Vidas infinitas, Energia infinita, Comecar com 10 vidas |
| Baku Baku Animal | Tempo sempre baixo |
| Baku Baku Animals | Tempo sempre baixo |
| Bank Panic | Vidas infinitas, Energia infinita, Tempo infinito, Bomba parada, Bonus de tempo maximo |
| Bart vs. the Space Mutants | Vidas infinitas, Invencivel, Tempo infinito, Mais tinta por lata, Tinta infinita, Energia infinita, Moedas infinitas, Objetivos completos |
| Bart vs. the World | Vidas infinitas, Invencivel, Energia infinita, 50 bolas por saco, Bolas vermelhas, Cartas sem limite, Sempre com a capa |
| Batman Returns | Vidas infinitas, Invencivel, Batarang forte |
| Battle Out Run | Tempo infinito, Tempo parado, Dinheiro infinito, Nitro infinito, Som FM ligado |
| Battlemaniacs | Vidas infinitas J1, Invencivel, Energia infinita, Continues infinitos, Vidas infinitas J2 |
| Black Belt | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Mata com um golpe, Escolher fase |
| Blade Eagle 3D | Vidas infinitas, Poder maximo, 2 naves extras, Modo 2D, Velocidade maxima |
| Bomber Raid | Vidas infinitas, Invencivel (piscando), Bombas de fragmentacao, Avioes infinitos |
| Bonanza Bros | Vidas infinitas, Invencivel (piscando), Invencivel apos morrer, Tempo infinito, Tempo parado, Continues infinitos, Escolher fase |
| Borgman | Energia infinita |
| Bram Stoker's Dracula | Vidas infinitas, Invencivel, Energia infinita |
| Bubble Bobble | Vidas infinitas, Invencivel, Tempo infinito, Tiros nao machucam, Acerta sempre, Bonus com mais tempo, Comecar com X e T, Monstro nao mata |
| Buggy Run | Dinheiro infinito, Nitro infinito, Cambio no maximo, Direcao no maximo, Mais espaco para itens, Minas infinitas, Motor no maximo, Pneus no maximo, Pontos infinitos J1, Sempre na ultima volta, Suspensao no maximo, Dinheiro infinito J2, Nitro infinito J2, Minas infinitas J2 |
| California Games | Tempo infinito, Tempo parado, Nao cai na BMX, Nao cai no skate, Tempo sempre baixo |
| Captain Silver | Vidas infinitas, Invencivel, Tempo infinito, Pulo alto, Comecar com a chave, Tiro de 5 estrelas |
| Casino Games | Dinheiro infinito, Aposta 9 moedas, Bolas infinitas, Comecar com dinheiro, Recebe 255 por fase |
| Castle of Illusion Starring Mickey Mouse | Vidas infinitas, Energia infinita, Tempo infinito, Invencivel, Invencivel apos um golpe, Tempo parado, Pulo alto |
| Championship Hockey | Rival nao pontua, Pontos altos |
| Chapolim x Dracula - Um Duelo Assustador | Vidas infinitas, Energia infinita |
| Cheese Cat-astrophe | Vidas infinitas, Invencivel, Energia infinita |
| Cheese Cat-astrophe Starring Speedy Gonzales | Vidas infinitas, Invencivel, Energia infinita |
| Choplifter | Vidas infinitas, Invencivel |
| Chouon Senshi Borgman | Energia infinita |
| Chuck Rock | Vidas infinitas, Invencivel, Energia infinita |
| Chuck Rock 2 | Vidas infinitas, Invencivel, Energia infinita |
| Chuck Rock II - Son of Chuck | Vidas infinitas, Invencivel, Energia infinita |
| Circuit, The | Tempo parado |
| Cloud Master | Vidas infinitas, Invencivel, Poder maximo, Magia tripla (botao 2), Velocidade maxima |
| Comical Machine Gun Joe | Vidas infinitas, Invencivel |
| Congo Bongo | Vidas infinitas |
| Cool Spot | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Tempo parado, Menu secreto, Abre a jaula |
| Cyber Shinobi | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Poder maximo, Ninjutsu infinito, Tiro infinito |
| Cyborg Hunter | Energia infinita, Bombas infinitas, Poder psiquico infinito, Todos os itens, Cartao 1, Cartao 2, Cartao 3, Comecar com mais energia, Item enche a energia, Item enche o poder, Ter arma de luz, Ter arma de raios, Ter arma psiquica, Ter escudo |
| Daffy Duck in Hollywood | Vidas infinitas, Invencivel |
| Danan the Jungle Fighter | Invencivel, Tempo infinito, Energia maxima, Energia infinita |
| Dead Angle | Vidas infinitas, Energia infinita, Escolher fase |
| Deep Duck Trouble | Vidas infinitas, Invencivel, Energia infinita |
| Deep Duck Trouble Starring Donald Duck | Vidas infinitas, Invencivel, Energia infinita |
| Desert Speedtrap | Vidas infinitas, Invencivel |
| Desert Speedtrap Starring Road Runner and Wile E. Coyote | Vidas infinitas, Invencivel |
| Desert Strike | Vidas infinitas, Municao infinita, Combustivel infinito, Blindagem 856, Blindagem 999, Blindagem infinita, Carga infinita, Hellfires infinitos, Hydras infinitos |
| Dick Tracy | Vidas infinitas, Energia infinita, Tempo infinito |
| Dinobasher Starring Bignose the Caveman | Vidas infinitas |
| Doki Doki Penguin Land - Uchuu Daibouken | Vidas infinitas, Tempo infinito, Ursos polares infinitos |
| Double Dragon | Vidas infinitas, Energia infinita, Invencivel, Inimigos sem energia, Comecar com mais energia, Vidas infinitas J2, Energia infinita J2 |
| Double Hawk | Vidas infinitas, Invencivel, Energia infinita, Bombas infinitas, Tiro rapido, Som FM ligado, Ter arma melhor, Ter mais velocidade |
| Double Target | Vidas infinitas, Invencivel, Invencivel apos um golpe, Energia infinita, Tempo infinito, Vidas infinitas J2 |
| Dragon - The Bruce Lee Story | Vidas infinitas, Invencivel |
| Dragon Crystal | Energia infinita, Comida infinita, Sobe de nivel rapido, Ter 90.000 de ouro, Ter arma, Ter armadura |
| Dynamite Duke | Vidas infinitas, Invencivel, Energia infinita, Creditos infinitos, Municao infinita, Super socos infinitos |
| Dynamite Dux | Vidas infinitas, Invencivel, Invencivel apos um golpe, Energia infinita, Demora nao tira energia, Som FM ligado |
| Dynamite Headdy | Vidas infinitas, Invencivel, Energia infinita |
| E-SWAT - City Under Siege | Energia infinita, Vidas infinitas, Invencivel, Tempo infinito, Especial infinito, Municao infinita, Mata o chefe num golpe, Recorde maximo, Ter o traje E |
| Earthworm Jim | Vidas infinitas, Invencivel |
| Ecco - The Tides of Time | Energia infinita, Atravessa paredes, Menu secreto |
| Ecco the Dolphin | Energia infinita, Menu secreto, Ar infinito |
| Ecco the Dolphin - Tides of Time | Energia infinita, Atravessa paredes, Menu secreto |
| Elevator Action | Vidas infinitas |
| Enduro Racer | Invencivel, Tempo infinito, Tempo parado, Escolher fase, Pontos infinitos |
| F1 | Tempo da volta parado |
| F1 Championship | Tempo da volta parado |
| Family Games | Ter muito dinheiro |
| Fantastic Dizzy | Vidas infinitas |
| Fantasy Zone | Vidas infinitas, Invencivel, Armas infinitas, Dinheiro infinito, Ter bomba dupla, Ter laser, Ter tiro largo, Ter asas grandes, Ter motor a jato, Ter motor turbo, Sempre com laser, Sempre tiro de 7 lados |
| Fantasy Zone - The Maze | Vidas infinitas, Termina a fase rapido, Vidas infinitas J2 |
| Fantasy Zone 2 - The Tears of Opa-Opa | Vidas infinitas, Energia infinita, Escudo infinito, Armas infinitas, Bombas infinitas |
| Fantasy Zone 3 - The Maze | Vidas infinitas, Termina a fase rapido, Vidas infinitas J2 |
| Felipe em Acao | Vidas infinitas |
| Ferias Frustradas do Picapau | Vidas infinitas, Energia infinita |
| Final Bubble Bobble | Vidas infinitas, Invencivel, Tempo infinito, Tiros nao machucam, Acerta sempre, Bonus com mais tempo, Comecar com X e T, Monstro nao mata |
| Fire & Forget 2 | Vidas infinitas, Combustivel infinito, Foguetes infinitos, Voo infinito |
| Fire & Ice | Vidas infinitas, Invencivel, Flocos de neve infinitos |
| Flash, The | Vidas infinitas, Invencivel, Invencivel apos um golpe, Energia infinita, Tempo infinito, Especial infinito, Escolher fase, Fogo nao machuca |
| Flicky | Vidas infinitas, Invencivel, Termina a fase rapido |
| Flintstones, The | Vidas infinitas, Tempo infinito, Tinta infinita (fase 1) |
| Forgotten Worlds | Invencivel, Energia infinita, Dinheiro infinito, Tiro rapido, Pular fase, Ter armadura, Ter pedra de voo, Ter pocao da vida |
| Fushigi no Oshiro Pit Pot | Vidas infinitas |
| G-Loc Air Battle | Tempo infinito, Misseis infinitos, Blindagem infinita |
| Gain Ground | Vidas infinitas, Invencivel, Tempo infinito |
| Galactic Protector | Vidas infinitas, Invencivel, Energia infinita |
| Galaxy Force | Energia infinita, Dano infinito |
| Gangster Town | Energia infinita, Energia infinita J2 |
| Gauntlet | Energia infinita, Creditos infinitos J1, Chaves infinitas, Bonus sem tempo, Pocoes infinitas, Sem monstros novos, Energia infinita J2, Creditos infinitos J2 |
| George Foreman's KO Boxing | Energia infinita, Tempo infinito, Rival sem energia, Movimento infinito, Recuperacao infinita, Super socos infinitos |
| Geraldinho | Vidas infinitas |
| Ghost House | Vidas infinitas, Energia infinita |
| Ghostbusters | Tempo infinito, Dinheiro infinito, Poder infinito, Cacadores infinitos, Comecar com dinheiro, Itens do carro infinitos, Sem dirigir, Sem inimigos |
| Ghouls'n Ghosts | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Magia infinita, Menu secreto, Energia sempre cheia, Sapatos com pregos |
| Global Defense | Vidas infinitas, Energia infinita, Armas infinitas |
| Global Gladiators | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Menu secreto |
| Golden Axe | Vidas infinitas, Energia infinita, Magia infinita, Invencivel, Continues infinitos, Mata com um golpe |
| Golden Axe Warrior | Invencivel, Energia infinita, Mata com um golpe, Dinheiro infinito, Magia infinita, Chaves infinitas, Comecar com magia maxima, Comecar com mais energia, Energia sempre cheia, Itens nao somem, Macas de ouro infinitas, Penas infinitas, Protecao mais longa, Ter a canoa |
| Golf Mania | Poder maximo, Nivel maximo, Precisao maxima, Sempre na 1a tacada, Sorte maxima |
| Golfamania | Poder maximo, Nivel maximo, Precisao maxima, Sempre na 1a tacada, Sorte maxima |
| Golgo 13 | Vidas infinitas, Invencivel, Tempo infinito, Termina a fase rapido |
| Golvellius | Invencivel, Energia infinita, Dinheiro infinito, Atravessa paredes, 3 aneis verdes, Comecar com braceletes, Pontes prontas, Super espada |
| Golvellius - Valley of Doom | Invencivel, Energia infinita, Dinheiro infinito, Atravessa paredes, 3 aneis verdes, Comecar com braceletes, Pontes prontas, Super espada |
| GP Rider | Tempo infinito, Tempo parado |
| Great Baseball | Rival nao pontua, Pontos altos |
| Great Basketball | Energia infinita, Rival nao pontua |
| Great Football | Rival nao pontua, Pontos altos |
| Great Golf | Descansos infinitos, Sempre na 1a tacada |
| Great Soccer | Rival nao pontua, Pontos altos, Tempo infinito |
| Great Volleyball | Rival nao pontua, Pontos altos |
| Gulkave | Vidas infinitas, Invencivel, Escudo infinito |
| H.E.R.O. | Vidas infinitas, Bombas infinitas |
| Haja no Fuuin | Energia infinita |
| Hang-On | Tempo infinito, Tempo parado |
| Hang-On & Astro Warrior | Vidas infinitas, Invencivel, Tempo infinito, Vidas infinitas J2 |
| Hang-On & Safari Hunt | Tempo infinito, Tempo parado, Municao infinita |
| Hang-On 2 | Tempo infinito, Tempo parado |
| Heavyweight Champ | Energia infinita, Tempo infinito, Rival sem energia, Pontos infinitos, Vence rapido |
| Heroes of the Lance | Energia Goldmoon, Energia Sturm, Energia Caramon, Energia Tanis, Energia Tasslehoff |
| Hokuto no Ken | Vidas infinitas, Energia infinita, Tempo infinito, Escolher fase |
| Home Alone | Vidas infinitas, Tempo parado |
| Hook | Invencivel, Vidas infinitas, Energia infinita, Voo infinito |
| Hustle Chummy | Vidas infinitas |
| Impossible Mission | Tempo infinito, Tempo parado |
| Incredible Crash Dummies, The | Vidas infinitas, Tempo infinito |
| Incredible Hulk, The | Vidas infinitas, Energia infinita |
| Indiana Jones and the Last Crusade | Invencivel, Energia infinita, Tempo infinito, Chicotes infinitos, Comecar com 9 vidas |
| James 'Buster' Douglas Knockout Boxing | Invencivel, Energia infinita, Tempo infinito, Rival sem energia, Pontos infinitos, Super socos infinitos, Vence rapido |
| James Bond 007 - The Duel | Invencivel, Ter energia cheia, Energia infinita, Vidas infinitas |
| James Pond 2 - Codename Robocod | Vidas infinitas, Invencivel, Invencivel apos um golpe, Continues infinitos, Comecar com mais energia, Espinhos nao machucam |
| Joe Montana Football | Rival nao pontua, Pontos altos |
| Jornada do Mymo | Vidas infinitas |
| Jungle Book, The | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Bumerangue, Pistola de banana, Escolher fase |
| Jurassic Park | Invencivel, Energia infinita |
| Kenseiden | Vidas infinitas, Energia infinita, Invencivel, Invencivel apos um golpe |
| Klax | Creditos infinitos, Gotas infinitas |
| Krusty's Fun House | Vidas infinitas, Invencivel, Termina a fase rapido |
| Kujakuou | Energia maxima |
| Kung Fu Kid | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Sem game over |
| Land of Illusion Starring Mickey Mouse | Vidas infinitas, Energia infinita, Tempo infinito, Ar infinito na agua, Invencivel, Pulo alto, Tempo parado, Ar infinito |
| Laser Ghost | Energia infinita, Tempo infinito, Especial infinito |
| Legend of Illusion Starring Mickey Mouse | Vidas infinitas, Energia infinita |
| Lemmings | Tempo infinito, Lemmings a vontade, Sempre salva 100% |
| Line of Fire | Vidas infinitas, Invencivel, Energia infinita, Continues infinitos, Misseis infinitos, Menu secreto, Modo 2D |
| Lion King, The | Vidas infinitas, Invencivel, Energia infinita |
| Loderunner | Vidas infinitas |
| Lord of the Sword | Invencivel, Energia infinita |
| Lucky Dime Caper Starring Donald Duck, The | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Tempo parado, Mata com um golpe, Escolher fase, Martelo no maximo, Voar |
| Machine Gun Joe | Vidas infinitas, Invencivel |
| Magali no Castelo do Dragao | Invencivel, Ter 99 de ouro |
| Makai Retsuden | Vidas infinitas, Energia infinita, Tempo infinito |
| Marble Madness | Tempo infinito, Escolher fase |
| Marksman Shooting & Trap Shooting | Municao infinita |
| Master Mega Man | Invencivel, Energia infinita, Tempo infinito, Pocoes infinitas, Dinheiro infinito, Espada lendaria, Armadura lendaria, Pulo enorme, Armas infinitas, Pulo alto, Comecar botas com asas, Comecar com a chave, Comecar com a espada, Comecar com a luva, Comecar com escudo |
| Master of Darkness | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Tempo parado, Municao infinita, Menu secreto |
| Master Smash Brothers V1.0 | Vidas infinitas |
| Masters of Combat | Energia infinita, Tempo infinito, Jogar como Alien, Ate 99 continues, Libera o Alien, Mais opcoes no menu |
| Maze Hunter 3-D | Vidas infinitas, Modo 2D, Sapatos com pregos, Tenis de poder, Tenis de pulo, Ter a barra, Ter a chave, Traje de luz, Traje que absorve |
| Maze Walker | Vidas infinitas, Modo 2D |
| Megumi Rescue | Vidas infinitas, Energia infinita, Cama elastica maior |
| Mercs | Energia infinita, Tempo infinito, Bombas infinitas, 1o chefe nao atira, Energia sempre cheia, Ter lanca-chamas, Ter lanca-foguetes, Ter rifle no maximo, Ter tiro espalhado |
| Michael Jackson's Moonwalker | Vidas infinitas, Invencivel, Energia infinita, Chapeu infinito |
| Mick & Mack as the Global Gladiators | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Menu secreto |
| Mickey Mouse - Castle of Illusion | Vidas infinitas, Energia infinita, Tempo infinito, Invencivel, Invencivel apos um golpe, Tempo parado, Pulo alto |
| Mickey Mouse - Land of Illusion | Vidas infinitas, Energia infinita, Tempo infinito, Ar infinito na agua, Invencivel, Pulo alto, Tempo parado, Ar infinito |
| Mickey Mouse - Legend of Illusion | Vidas infinitas, Energia infinita |
| Micro Machines | Vidas infinitas, Tempo parado, Sempre em primeiro, Escolher fase, Carro mais rapido, Rivais explodem, Rivais mais faceis, Sempre na ultima volta, Super derrapagem, Vence com 1 volta |
| Miracle Warriors - Seal of the Dark Lord | Energia infinita, Dinheiro maximo, Atravessa paredes, Cajados infinitos, Energia - Personagem 2, Energia - Personagem 3, Energia - Personagem 4, Ervas infinitas, Esferas infinitas, Nozes infinitas, Pedras infinitas, Penas infinitas, Personagem 1 sobe rapido, Personagem 2 sobe rapido |
| Missile Defense 3D | Misseis destruidos, Modo 2D, Ter laser |
| Monica 3 | Invencivel, Energia infinita, Dinheiro maximo, Atravessa paredes, Pula no ar, Comecar com mais energia, Ter todo o equipamento |
| Monica no Castelo do Dragao | Invencivel, Ter 99 de ouro |
| Montezuma's Revenge Featuring Panama Joe | Vidas infinitas, Invencivel, Pula telas |
| Mortal Kombat | Energia infinita, Rival sem energia, Continues infinitos, Tempo infinito, Codigo do sangue, Invencivel J1, Creditos infinitos, Energia infinita J2 |
| Mortal Kombat 2 | Energia infinita, Rival sem energia, Continues infinitos, Tempo infinito, Creditos infinitos, Rival nunca vence, Escolhe os chefes, Vence rapido, Energia infinita J2 |
| Mortal Kombat 3 | Creditos infinitos, Vence rapido |
| Ms. Pac-man | Vidas infinitas, Invencivel, Invencivel sem acabar, Escolher fase, Invencibilidade infinita, Vidas infinitas J2, Comecar com 15 vidas |
| My Hero | Vidas infinitas, Invencivel, Mata o chefe num golpe, Escudo infinito |
| Natal do Mymo | Vidas infinitas |
| Nekyuu Kousien | Rival nao pontua |
| New Zealand Story, The | Vidas infinitas, Invencivel, Invencivel (piscando), Tempo infinito, Invisivel |
| Ninja Gaiden | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Armas infinitas, Mata o chefe num golpe, Chefe sem protecao, Ter arma |
| Ninja Princess | Vidas infinitas, Tempo infinito |
| Ninja, The | Vidas infinitas, Invencivel |
| Olympic Gold | Tempo infinito, Flechas infinitas, Folego infinito |
| Opa Opa | Vidas infinitas |
| Operation Wolf | Energia infinita, Municao infinita, Granadas infinitas, Sem batalhas |
| Ottifants, The | Invencivel, Pular fase |
| Out Run 3-D | Tempo infinito, Tempo parado, Modo 2D |
| Out Run Europa | Energia infinita, Tempo infinito, Tempo parado, Municao infinita, Escudo infinito, Nitro infinito, Turbos infinitos |
| OutRun | Tempo infinito |
| Pac Mania | Vidas infinitas |
| Paperboy | Vidas infinitas, Jornais infinitos |
| Parlour Games | Ter muito dinheiro |
| Party Games | Ter muito dinheiro |
| Penguin Land | Vidas infinitas, Tempo infinito, Ovos infinitos, Ursos polares infinitos |
| PGA Tour Golf | Sempre na 1a tacada, Tacada mais longa, Tacada muito longa, Vento forte |
| Phantasy Star | HP infinito - Alis, HP infinito - Myau, HP infinito - Odin, HP infinito - Noah, MP infinito - Alis, MP infinito - Noah, Ataque maximo - Alis, Dinheiro infinito, Dinheiro maximo, MP infinito - Myau, 255 Meseta por inimigo, 28 itens, Ataque maximo - Myau, Ataque maximo - Noah, HP infinito, MP infinito, Atravessa paredes, Poder maximo |
| Pit Fighter | Energia infinita, Tempo infinito, Creditos infinitos, Rival sem energia, Rival sem especial, Rival sem estrelas, Especial infinito, Estrelas ao maximo, Quedas infinitas |
| Pitfall II | Vidas infinitas, Invencivel, Anda sobre a agua |
| Pokemon Master V2.0 | Vidas infinitas |
| Populous | Poder maximo |
| Poseidon Wars 3D | Modo 2D |
| Power Strike | Vidas infinitas, Invencivel, Especial infinito, Especial nao diminui, Especial no maximo, Municao infinita, Arma no maximo, Mantem a arma, Sempre vem melhorias |
| Power Strike 2 | Vidas infinitas, Invencivel, Especial no maximo, Menu secreto, Arma no maximo, Mantem a arma, Mantem o especial, Protecao mais longa |
| Predator 2 | Invencivel |
| Prince of Persia | Invencivel, Energia infinita, Tempo infinito, Portoes sem espinhos, Queda nao machuca |
| Pro Wrestling | Invencivel, Energia infinita, Tempo infinito |
| Psychic World | Energia infinita, HP infinito, Poder psiquico infinito |
| Psycho Fox | Vidas infinitas, Invencivel, Pula no ar |
| Putt & Putter | Bolas infinitas, Sempre na 1a tacada |
| Quartet | Vidas infinitas, Invencivel, Invencivel apos um golpe, Energia infinita, Tempo infinito, Vidas infinitas J2 |
| Quest for the Shaven Yak Starring Ren Hoek & Stimpy | Vidas infinitas - Ren, Vidas infinitas - Stimpy, Invencivel |
| R-Type | Vidas infinitas, Invencivel, Continues infinitos, Mantem os misseis, Ter misseis |
| R.C. Grand Prix | Tempo infinito, Tempo parado, Dinheiro infinito, Sempre em primeiro |
| R.H.W. 2000 | Vidas infinitas |
| Rainbow Islands | Vidas infinitas, Invencivel, Invencivel sem acabar, Todos os diamantes P, Escolher fase, Agua nao sobe |
| Rainbow Islands - The Story of Bubble Bobble 2 | Vidas infinitas, Invencivel, Invencivel sem acabar, Todos os diamantes P, Escolher fase, Agua nao sobe |
| Rambo - First Blood Part 2 | Vidas infinitas, Invencivel, Flechas infinitas, Flechas-bomba J1, Vidas infinitas J2, Flechas infinitas J2, Flechas-bomba J2 |
| Rambo 3 | Invencivel, Energia infinita, Municao infinita, Garrafas infinitas, Granadas infinitas, Som FM ligado |
| Rampage | Vidas infinitas J1, Invencivel, Energia infinita J1, Vidas infinitas J2, Energia infinita J2 |
| Rampart | Sempre 3 canhoes, Sempre 4 canhoes, Tempo mais lento |
| Rastan | Energia infinita, Invencivel, Continues infinitos, Energia maxima, Ter todos os itens |
| Reggie Jackson Baseball | Rival nao pontua, 20 home runs, Pontos altos |
| Ren & Stimpy - Quest for the Shaven Yak, The | Vidas infinitas - Ren, Vidas infinitas - Stimpy, Invencivel |
| Renegade | Vidas infinitas, Invencivel, Energia infinita, Tempo parado, Mata com um golpe |
| Rescue Mission | Vidas infinitas |
| Robocop 3 | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Mata com um golpe, Municao infinita, Lanca-chamas infinito, Lanca-misseis infinito, Laser infinito, Ter todas as armas, Tiro triplo infinito |
| RoboCop versus The Terminator | Vidas infinitas, Invencivel, Energia infinita, Tiro rapido, Ter arma |
| Robocop vs. Terminator | Vidas infinitas, Invencivel, Energia infinita, Tiro rapido, Ter arma |
| Rocky | Energia infinita, Rival sem energia, 99 golpes (treino), Juiz nao conta ate 10, Rocky no canto |
| Rodrigo o Resgate | Vidas infinitas, Invencivel, Energia infinita, Pula no ar, Pulo alto, Tiro rapido, Escolher fase, 40 bonecos, Barra infinita, Comecar com martelos, Item enche a energia, Sem morte instantanea, Ter o skate |
| Running Battle | Invencivel, Vidas infinitas, Energia infinita, Municao infinita |
| Rygar | Vidas infinitas, Invencivel, Invencivel sem acabar, Tempo infinito, Tempo parado, Comecar com 6 vidas |
| Safari Hunt | Tempo infinito, Tempo parado |
| Sagaia | Vidas infinitas, Invencivel, Creditos infinitos |
| Sapo Xule - O Mestre do Kung Fu | Vidas infinitas, Energia infinita, Tempo infinito |
| Sapo Xule - S.O.S Lagoa Poluida | Vidas infinitas |
| Sapo Xule vs. os Invasores do Brejo | Vidas infinitas |
| Satellite 7 | Vidas infinitas J1, Invencivel, Vidas infinitas J2 |
| Schtroumpfs Autour du Monde, Les | Invencivel, Vidas infinitas |
| Scramble Spirits | Vidas infinitas, Invencivel |
| SDI | Energia infinita |
| Secret Command | Vidas infinitas, Invencivel, Flechas infinitas |
| Secret Commando | Vidas infinitas, Invencivel, Flechas infinitas |
| Sega Galaga | Vidas infinitas |
| Sega World Tournament Golf | Sempre na 1a tacada |
| Seishyun Scandal | Vidas infinitas |
| Sensible Soccer | Rival nao pontua, Pontos altos |
| Shadow Dancer | Vidas infinitas, Invencivel, Especial infinito |
| Shadow of the Beast | Vidas infinitas, Invencivel, Energia infinita |
| Shanghai | Tempo infinito, Termina a fase rapido |
| Shinobi | Vidas infinitas, Energia infinita, Invencivel, Pulo alto, Dano minimo, Energia maxima |
| Simpsons, The - Bart vs. The Space Mutants | Vidas infinitas, Invencivel, Tempo infinito, Mais tinta por lata, Tinta infinita, Energia infinita, Moedas infinitas, Objetivos completos |
| Simpsons, The - Bart vs. The World | Vidas infinitas, Invencivel, Energia infinita, 50 bolas por saco, Bolas vermelhas, Cartas sem limite, Sempre com a capa |
| Sitio do Picapau Amarelo | Energia infinita, Vidas - Pedrinho, Vidas - Emilia |
| Slap Shot | Pontos altos, Sem goleiro rival, Super chutes |
| Smash TV | Vidas infinitas |
| Smurfs 2, The | Invencivel, Vidas infinitas |
| Smurfs, The | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Escolher fase |
| Solomon no Kagi | Vidas infinitas, Invencivel, Tempo infinito, Comecar com 5 vidas, Comecar com 9 vidas |
| Sonic Blast | Vidas infinitas, Invencivel, Aneis infinitos, Nao morre sem aneis, Nao perde os aneis |
| Sonic Boy 4 - Monster World | Invencivel, Energia infinita, Dinheiro maximo, Atravessa paredes, Pula no ar, Comecar com mais energia, Ter todo o equipamento |
| Sonic Chaos | Vidas infinitas, Invencivel, Pula no ar, Pulo alto, Escolher fase, Aneis infinitos, Nao morre sem aneis, Nao perde os aneis, Voo infinito |
| Sonic Spinball | Vidas infinitas, Continues infinitos |
| Sonic the Hedgehog | Vidas infinitas, Invencivel, Invencivel (com brilho), Tenis de velocidade, 6 esmeraldas, Sempre 50 aneis, Tempo parado, Tempo infinito, Continues infinitos, Pulo alto, Aneis infinitos, Bonus sem tempo, Nao morre sem aneis, Nao perde os aneis |
| Sonic The Hedgehog 2 | Vidas infinitas, 6 esmeraldas, Invencivel, Invencivel apos um golpe, Tempo infinito, Atravessa inimigos, Pula no ar, Aneis infinitos, Ar infinito, Comecar com aneis, Comecar com asa-delta, Itens nao acabam, Nao morre sem aneis, Nao perde os aneis, Escolher fase |
| Sonic vs. os Mauniks | Vidas infinitas |
| Sonic-Boy in Monster Land | Invencivel, Energia infinita, Tempo infinito, Pocoes infinitas, Dinheiro infinito, Espada lendaria, Armadura lendaria, Pulo enorme, Armas infinitas, Pulo alto, Comecar botas com asas, Comecar com a chave, Comecar com a espada, Comecar com a luva, Comecar com escudo |
| Soukoban | Atravessa paredes, Zero movimentos |
| Space Gun | Energia infinita |
| Space Harrier | Vidas infinitas, Invencivel apos morrer |
| Space Harrier 3D | Vidas infinitas, Modo 2D, Dificuldade facil, Dificuldade dificil |
| Space Invaders | Vidas infinitas, Invencivel |
| Special Criminal Investigation | Tempo infinito, Turbos infinitos |
| Speedball | Rival nao pontua |
| Speedball 2 | Tempo infinito, Tempo parado, Dinheiro infinito, Modo eletrico |
| Spellcaster | Invencivel, Energia infinita, MP infinito |
| Spider-Man - Return of the Sinister Six | Invencivel, Energia infinita, Teias infinitas |
| Spider-Man vs. the Kingpin | Energia infinita, Tempo infinito, Teias infinitas |
| Star Wars | Vidas infinitas, Invencivel, Energia infinita, Continues infinitos, Carro nao quebra |
| Street Fighter II | Energia infinita, Tempo infinito |
| Streets of Rage | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Policia sem limite, Sem armadilhas (fase 6) |
| Streets of Rage 2 | Vidas infinitas, Energia infinita, Tempo infinito |
| Strider | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Mata com um golpe |
| Strider 2 | Invencivel, Tempo infinito, Vidas infinitas, Energia infinita |
| Submarine Attack | Vidas infinitas, Invencivel |
| Sukeban Deka 2 | Energia infinita |
| Summer Games | Som FM ligado, Tempo sempre baixo |
| Super Kick Off | Tempo parado |
| Super Monaco GP | Tempo parado, Sempre em primeiro, Tempo da volta parado, Tempo sempre baixo, Tempo da volta parado J2, Carro nao quebra |
| Super Monaco GP 2 | Invencivel, Sempre em primeiro, Sempre em 6a marcha, Tempo da volta parado |
| Super Off-Road | Creditos infinitos, Rival sem nitro, Dinheiro infinito, Nitro infinito |
| Super Racing | Velocidade maxima |
| Super Smash T.V. | Vidas infinitas |
| Super Space Invaders | Vidas infinitas, Invencivel, Escudo infinito J1, Vidas infinitas J2, Escudo infinito J2, Comecar com 9 vidas, Comecar com 9 vidas J2, Comecar com 9 escudos, Comecar com 9 escudos J2 |
| Super Tennis | Rival nao pontua |
| Super Tetris | Fase nao acelera |
| Super Wonderboy - Monster World | Invencivel, Ter 99 de ouro |
| Superman | Invencivel, Energia infinita |
| Superman - The Man of Steel | Invencivel, Energia infinita |
| T2 - The Arcade Game | Creditos infinitos |
| Taito Chase H.Q. | Tempo infinito, Tempo parado, Continues infinitos, Turbos infinitos, Prende com uma batida |
| Taz-Mania | Vidas infinitas, Energia infinita, Forca infinita, Invencivel |
| Teddy Boy | Vidas infinitas, Invencivel, Tempo infinito, Vidas infinitas J2 |
| Teddy Boy Blues | Vidas infinitas |
| Teddy Boy e Geraldinho | Vidas infinitas |
| Tennis Ace | Rival nao pontua |
| Terminator 2 - Judgment Day | Invencivel, Municao infinita, Energia infinita, Tempo infinito |
| Terminator 2 - The Arcade Game | Creditos infinitos |
| Terminator, The | Invencivel, Energia infinita |
| Thunder Blade | Vidas infinitas, Continues infinitos |
| Time Soldiers | Vidas infinitas J1, Invencivel, Invencivel (piscando), Invencivel apos um golpe, Especial infinito J1, Especial nivel 3, Vidas infinitas J2, Especial infinito J2, Municao infinita, Mata o chefe num golpe |
| Tom & Jerry | Invencivel, Energia infinita, Continues infinitos |
| Tom and Jerry - The Movie | Invencivel, Energia infinita, Continues infinitos |
| Toto World 3 | Vidas infinitas, Energia infinita |
| Trans-Bot | Vidas infinitas, Energia infinita, Poder infinito, Sem batalhas |
| Treinamento Do Mymo | Vidas infinitas |
| Turma da Monica em O Resgate | Invencivel |
| TV Colosso | Vidas infinitas, Invencivel |
| Ultima IV - Quest of the Avatar | Tochas infinitas, Gemas infinitas, Chaves infinitas |
| Vampire | Vidas infinitas, Energia infinita, Tempo infinito, Tempo parado, Menu secreto |
| Vigilante | Vidas infinitas, Invencivel, Energia infinita, Tempo infinito, Ter nunchaku |
| Virtua Fighter Animation | Jogar com Dural, Energia infinita, Tempo infinito |
| Wanted | Invencivel, Energia infinita |
| Wimbledon | Rival nao pontua, Poder maximo, Folego maximo, Ganha quase todos, Habilidade maxima, Pontos infinitos, Velocidade maxima |
| Wimbledon 2 | Rival nao pontua, Poder maximo, Folego maximo, Habilidade maxima, Pontos infinitos, Velocidade maxima |
| Wolf Child | Invencivel, Vidas infinitas, Energia infinita |
| Wonder Boy | Vidas infinitas, Invencivel, Energia infinita, Pula no ar, Pulo alto, Tiro rapido, Escolher fase, 40 bonecos, Barra infinita, Comecar com martelos, Item enche a energia, Sem morte instantanea, Ter o skate, Energia sempre cheia |
| Wonder Boy 2 - Wonderboy in Monsterland | Invencivel, Energia infinita, Tempo infinito, Pocoes infinitas, Dinheiro infinito, Espada lendaria, Armadura lendaria, Pulo enorme, Armas infinitas, Pulo alto, Comecar botas com asas, Comecar com a chave, Comecar com a espada, Comecar com a luva, Comecar com escudo |
| Wonder Boy 5 - Wonder Boy in Monster World | Invencivel, Energia infinita, Dinheiro maximo, Atravessa paredes, Pula no ar, Comecar com mais energia, Ter todo o equipamento |
| Wonder Boy III - The Dragon's Trap | Energia infinita, Pocoes infinitas, Dinheiro infinito, Todas as magias, Pedras infinitas, Chaves infinitas, Invencivel, Acerta sempre, Acerta sempre (dragao), Bolas de fogo infinitas, Comecar Hawk-Man, Comecar Lion-Man, Comecar Lizard-Man, Comecar Mouse-Man |
| Wonder Boy in Monster Land | Invencivel, Energia infinita, Tempo infinito, Pocoes infinitas, Dinheiro infinito, Espada lendaria, Armadura lendaria, Pulo enorme, Armas infinitas, Pulo alto, Comecar botas com asas, Comecar com a chave, Comecar com a espada, Comecar com a luva, Comecar com escudo |
| Wonder Boy in Monster World | Invencivel, Energia infinita, Dinheiro maximo, Atravessa paredes, Pula no ar, Comecar com mais energia, Ter todo o equipamento |
| Woody Pop | Bolas infinitas |
| World Class Leaderboard | Sempre na 1a tacada |
| World Grand Prix | Tempo parado |
| World Soccer | Rival nao pontua |
| WWF Wrestlemania - Steel Cage Challenge | Rival com meia energia |
| X-Men - Mojo World | Invencivel, Energia infinita, Poder mutante infinito |
| Xenon 2 | Vidas infinitas, Energia infinita |
| Xenon 2 - Megablast | Vidas infinitas, Energia infinita |
| Ys - The Vanished Omens | Energia infinita, HP infinito, Dinheiro infinito, Defesa maxima, Experiencia maxima, Forca maxima |
| Zaxxon | Vidas infinitas, Combustivel infinito |
| Zaxxon 3D | Vidas infinitas, Invencivel, Combustivel infinito, Modo 2D |
| Zillion | Energia infinita, Tempo infinito, Continues infinitos, Poder maximo, Cartao vermelho, Cartoes infinitos, Ter a mira, Ter os disquetes, Comecar no nivel 9 |
| Zillion II - The Tri Formation | Vidas infinitas, Invencivel, Energia infinita, Um Z = arma maxima |
| Zool | Vidas infinitas, Invencivel |

## Sem espaço

Estes jogos têm códigos, mas não têm espaço livre para a firmware colocar os cheats:

Ace of Aces, Andre Agassi Tennis, Basket Ball Nightmare, Bonkers Wax Up!, Borderline, Champion Billards, Drol, Exerion, Great Ice Hockey, Monaco GP, Monopoly, Pro Yakyuu Pennant Race, The, Super Futebol, Taz in Escape from Mars, Ultimate Soccer, World Cup Italia '90, World Cup USA 94, World Games.
