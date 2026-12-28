# Testes da versão atual

Firmware **VS: 2.4**, em 28/12/2026. Como repetir está em [testes/LEIA-ME.md](../testes/LEIA-ME.md).

## No console

Confirmada no Master System com o EverDrive. Os jogos de cada teste estão em [JOGOS-TESTADOS.md](JOGOS-TESTADOS.md).

## No emulador

| Teste | Resultado |
|---|---|
| Firmware completa com jogos sintéticos: menus, gravação, pause, volta ao menu, saves, capas e opções | 577 verificações, nenhuma falha |
| Pastas exatamente cheias, em cartões com vários tamanhos de bloco | 46 de 46. A 2.3 falhava em 20 |
| Pasta `SAVE` exatamente cheia: acha os cheats e as cores, e grava o save | 25 de 25 |
| Todas as pastas de um cartão real | Abrem todas. Fora a que dava erro, as telas são iguais às da 2.3 |
| Gravar 695 jogos sem cheats, comparado com a 2.0 | Iguais |
| Save e load em 508 jogos, comparado com a 2.0 | Mesmo resultado |
| Atualizar da 2.3 e voltar | Sem falhas |
| Lugar do pause nos 695 jogos: a regra nova do EDMS-Pause contra a antiga | Igual em todos |
| Cheats: lista, marcar e desmarcar, gravação byte a byte, jogo andando e save com e sem cheat | Sem falhas nas 93 versões de jogos em que a última lista mudou |

**Golden Axe (UE):** ao carregar, duas cores que piscam podem voltar em outro tom até o jogo atualizá-las. É um limite conhecido, que já existia nas versões anteriores.

A prova de cargas dos 525 jogos que aceitam save state é de uma versão anterior, com as mesmas fichas. O resultado, 87% de cargas certas, está no [RELATORIO-SAVE-STATE.md](RELATORIO-SAVE-STATE.md).

## EDMS Cover Tools 1.1

| Teste | Resultado |
|---|---|
| Instalar, atualizar, repor arquivo que falta, ficar sem internet, arquivo estragado e janela em três idiomas, com cartão e GitHub de mentira | 31 verificações, nenhuma falha |

## O que os testes não garantem

- O emulador só chega ao começo dos jogos e não imita o console por completo.
- O som não foi testado.
- Jogos fora do cartão usado nos testes não foram avaliados.
- Nem todo cheat foi visto fazendo efeito: a partida de teste nem sempre chega ao ponto em que ele age.
