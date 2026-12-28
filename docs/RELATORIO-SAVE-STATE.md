# Relatório: save state em todos os jogos do cartão

> Este é o estudo que deu origem à `savestate5`. As versões 2.0 e 2.4 usam as mesmas fichas, então os resultados continuam valendo.

Data: 27/12/2026. Firmware avaliada: `MSOS-savestate5.mso` com o arquivo `save-states.dat`.

## Resumo

- **Causa do defeito:** o Master System não deixa ler as cores que estão na tela. Ao carregar, a firmware não tinha de onde tirar essas cores quando o jogo não guarda uma cópia delas.
- **Solução:** a firmware agora lê do cartão uma ficha para cada jogo. A ficha diz onde estão as cores ou faz o jogo passar a guardá-las. O arquivo do jogo no cartão não muda.
- **Resultado no emulador:** de 59% para **87%** de cargas certas, nos 525 jogos do cartão que aceitam save state.
- **Rambo: First Blood Part 2 e Rastan**, os dois em que o defeito apareceu no console: 16 de 16 cargas certas em cada um.
- **No console:** a `savestate5` foi confirmada depois deste estudo. Os números abaixo são do emulador.

## O que foi lido

| | Quantidade |
|---|---|
| Arquivos de jogo na cópia do cartão | 1806 |
| Arquivos de Master System, SG-1000 e SC-3000 | 1531 |
| Jogos diferentes entre eles (sem contar repetidos) | 695 |
| Aceitam save state | 525 jogos (1204 arquivos) |
| Não aceitam | 170 jogos (327 arquivos) |

A pasta do cartão só foi lida. Nada foi alterado nela.

## O que foi testado

1. **Leitura do funcionamento:** cada um dos 525 jogos rodou no emulador com botões sorteados, enquanto eu anotava toda instrução que manda cores ou ajustes para o vídeo e toda memória usada.
2. **Montagem das fichas:** para cada jogo, um programa gerou várias soluções possíveis e testou da mais completa para a mais simples.
3. **Prova de cargas:** até 16 cargas por jogo, salvando em um ponto e carregando em outro, com cores diferentes na tela. A versão 4 e a versão 5 passaram pelo mesmo sorteio.
4. **Jogo longo:** cada jogo com remendo jogou alguns minutos sem salvar, ao lado do original, para ver se continuava normal. Foram cerca de 15 horas de jogo.
5. **Gravação:** a firmware de verdade gravou as 319 versões de jogos que têm ficha. Todas ficaram idênticas ao que foi testado.
6. **Funções antigas:** pause, volta ao menu, save normal, atualização da versão 4 para a 5 e volta para a 4. Tudo passou.

## Comparação: versão 4 e versão 5

| | Versão 4 | Versão 5 |
|---|---|---|
| Cargas certas | 4721 de 7946 (59%) | 6891 de 7938 (87%) |
| Jogos com todas as cargas certas | 149 | 347 |
| Cargas com cor errada | 2608 | 645 |
| Cargas com ajuste de vídeo errado | 1713 | 739 |
| Cargas com imagem errada | 78 | 46 |

Uma mesma carga pode ter mais de um defeito.

**Sobre o 87%:** na primeira prova geral o resultado foi 85%. Ela mostrou remendos ruins, que troquei ou tirei, e só os jogos trocados foram testados de novo. Por isso o número final pode estar um pouco otimista.

### Situação dos jogos

| Situação | Jogos | Arquivos no cartão |
|---|---|---|
| Corrigido: errava e agora acertou tudo | 198 | 475 |
| Certo: já acertava tudo e continua | 149 | 299 |
| Melhorou, mas ainda erra às vezes | 53 | 140 |
| Quase sempre certo (80% ou mais), sem melhora clara | 25 | 71 |
| Ainda erra | 81 | 180 |
| O teste não conseguiu cargas suficientes | 19 | 39 |
| Não aceita save state | 170 | 327 |

A lista completa está em [jogos-save-state.md](jogos-save-state.md), e a planilha em [jogos-save-state.csv](jogos-save-state.csv).

### Alguns jogos conhecidos

| Jogo | Versão 4 | Versão 5 |
|---|---|---|
| Rambo: First Blood Part 2 | 11/16 | 16/16 |
| Rastan | 6/16 | 16/16 |
| Mortal Kombat 3 | 1/16 | 16/16 |
| Taz-Mania (Europe) | 0/11 | 11/11 |
| Castle of Illusion (BR) | 5/16 | 16/16 |
| Legend of Illusion | 5/16 | 16/16 |
| Streets of Rage | 6/16 | 16/16 |
| Altered Beast (BR) | 5/16 | 16/16 |
| Shinobi (BR) | 8/16 | 16/16 |
| Dick Tracy | 9/16 | 16/16 |
| Sonic 1 e 2, Phantasy Star (Brazil), Alex Kidd in Miracle World (BR) | tudo certo | tudo certo |
| Golden Axe | 13/16 | 13/16 |
| OutRun | 3/16 | 3/16 |
| Mortal Kombat (UE) | 3/16 | 3/16 |

## Por que o defeito aparecia em ciclos

O número de cargas não era a causa. O que importa é quais cores estão na tela na hora de carregar: se são as mesmas do save, parece certo; se são outras, aparece errado. Quando o jogo manda as cores de novo, como ao pausar e voltar no Rastan, tudo se conserta.

## A solução

| O que a ficha faz | Versões de jogos |
|---|---|
| Aplica um remendo: o jogo passa a anotar as cores ou os ajustes de vídeo | 237 |
| Só informa onde o jogo já guarda as cores, ou quando não salvar | 82 |

O remendo só existe na flash do EverDrive e some quando outro jogo é gravado. Os detalhes técnicos estão em [COMO-FUNCIONA.md](COMO-FUNCIONA.md).

## Problemas que os testes acharam e que foram corrigidos

- **Altered Beast** ficava parado na primeira tela com o primeiro remendo escolhido. Foi trocado por outro, que joga normalmente.
- **My Hero, Video Flipper e uma demo** receberiam um remendo além do fim do arquivo, que a firmware não grava. Ficaram sem remendo.
- **Restos na memória:** a firmware deixava lixo na memória ao iniciar o jogo, o que poderia estragar os ajustes de vídeo no console. Agora ela limpa essa área.
- **Cópias modificadas** eram confundidas com o jogo original. A identificação do jogo mudou para separar as duas.
- **Cyber Shinobi, Space Harrier (UE), Galaxy Force (Europe), Zaxxon 3D e Dump Matsumoto:** o remendo atrasava o vídeo ou mudava o andamento do jogo. Ficaram como na versão 4.

## O que ainda não tem solução

**81 jogos ainda erram.** Os motivos principais:

| Motivo | Jogos |
|---|---|
| Não há espaço livre dentro do jogo para o remendo | 43 |
| O remendo atrasaria o vídeo | 10 |
| O remendo não acompanhou todas as cores | 6 |
| O jogo manda as cores por código que roda na memória, ou de um jeito que o gerador não trata | 8 |
| Outros | 14 |

Os mais conhecidos são OutRun, Mortal Kombat 1, Alex Kidd in Miracle World japonês e Aladdin (BR).

**170 jogos não aceitam save state:**

| Motivo | Jogos |
|---|---|
| Sem espaço livre no jogo para o comando | 114 |
| Interrupção de um tipo não suportado | 30 |
| Só cabe o pause simples | 17 |
| Outros | 9 |

**Pontos de atenção:**

- **After Burner:** o remendo ficou no limite no teste de jogo longo, passando em uma rodada e reprovando em outra. Falta conferir no console se aparece sujeira na imagem.
- **Pequena queda:** seis jogos tiveram uma ou duas cargas certas a menos que na versão 4 (Daffy Duck, Kenseiden em francês, Krusty's Fun House, Superman Europe, Vampire em francês e World Soccer). É uma diferença pequena, que pode ser do sorteio.
- **Jogos fora deste cartão** não têm ficha e funcionam como na versão 4.

## Próximo passo possível

O maior grupo sem solução é o dos jogos sem espaço livre: 43 que ainda erram e 114 que nem aceitam save state. A saída seria colocar o código novo em um banco livre da flash, fora do jogo, como já é feito com o próprio save state. É uma mudança maior.
