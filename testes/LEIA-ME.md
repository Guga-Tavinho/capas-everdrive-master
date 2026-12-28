# Testes

Precisam de Node.js, Python 3 e bash (o do Git para Windows serve). O emulador (`emu/z80.js` e `emu/ed.js`) foi escrito para este projeto. Ele imita o console, o EverDrive e o cartão SD o suficiente para rodar a firmware de verdade.

| Arquivo | O que é |
|---|---|
| `novo.SMS` | A firmware atual (VS: 2.4), igual a `Firmware/MSOS.mso` |
| `v10.SMS` | A versão 2.0, usada como referência do save state |
| `v5.SMS` | A `savestate5`, usada como referência |
| `base/MSOS.SMS` | A firmware sem pause, compilada do commit `f1898a0` |
| `emu/pub.mso` | A primeira firmware publicada (1.0) |
| `emu/pause_patch.py` | Cópia de `tools/pause_patch.py`. Atualize as duas juntas |

## Sem ROMs

```
bash rodar.sh
```

Leva menos de 1 minuto e testa a `novo.SMS`. Para testar outra, passe o caminho: `bash rodar.sh ../Source/MSOS.SMS`. Os detalhes ficam em `saida/`.

| Teste | O que confere |
|---|---|
| `a` a `m` | Firmware completa com jogos sintéticos: menu, gravação, pause, volta ao menu e saves |
| `o` | As três opções do menu ficam guardadas, e os valores das versões antigas continuam valendo |
| `q` | As oito combinações de Pause, Save State e Voltar ao menu |
| `capa` | A imagem das capas continua idêntica à da firmware sem pause |
| `cmp` | A firmware põe o pause no mesmo lugar que o `pause_patch.py` |
| `atualiza-*` e `volta-*` | Atualizar a partir de outra versão e voltar |

`emu/telas.js` tira fotos dos menus: `node telas.js ../novo.SMS prefixo_`, dentro de `emu/`.

Pastas exatamente cheias, também sem ROMs (o último número divide o trabalho, de `0/4` a `3/4`):

```
cd cartao
node cheia.js ../novo.SMS 0/4
```

## Com as suas ROMs

As ROMs não estão aqui. Dentro de `sd/`, com o cartão no computador:

```
python lista.py CAMINHO/tools .
python lista_m.py CAMINHO/tools .
```

Use o caminho completo da pasta `tools`. O `lista.py` lê a unidade `H:`; troque a letra nele se a sua for outra. Ele copia os jogos para `sd/roms/`. **Não envie essa pasta para o GitHub.**

O `lista_m.json` que já está aqui é a lista usada nos testes, com 695 jogos: nome, identificação e lugar do pause. O segundo comando troca essa lista pela sua.

Os testes de save state, os de cheats e o gerador do `save-states.dat` estão em [estados/](estados/LEIA-ME.md). O `cartao/save_cheia.js` confere a pasta `SAVE` exatamente cheia.

## Compilar

```
OPT="--max-allocs-per-node 30000" bash compilar.sh CAMINHO/Source
```

Usa o SDCC 3.3.0 em `C:/SDCC` e gera `MSOS.SMS` na pasta `Source`. Renomeie para `.mso` para instalar. Confira se `_CODE` ficou abaixo de 31.232 bytes e rode os testes de novo.

## Programas do Windows

```
python gui/firmware.py ../tools --janela fotos
```

Testa a instalação da firmware pelo EDMS Cover Tools, com um cartão e um GitHub de mentira. O `gui/teste.py` testa a janela do EDMS-Pause.
