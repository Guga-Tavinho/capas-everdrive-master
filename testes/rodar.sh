#!/bin/bash
# Roda os testes que nao precisam de ROM. Uso, dentro de testes/: bash rodar.sh [firmware]
# Sem argumento testa novo.SMS. Usa 8 processos (mude com P=4) e leva menos de 1 minuto.
D="$(cd "$(dirname "$0")" && pwd)"; FW="$(realpath "${1:-$D/novo.SMS}")"; [ -f "$FW" ] || { echo "nao achei $FW"; exit 1; }
cd "$D" || exit 1; command -v cygpath >/dev/null && FW="$(cygpath -m "$FW")"
S=saida; mkdir -p $S; rm -f $S/*.log
export FW S
um(){ cd emu; eval "timeout 280 $2" > "../$S/$1.log" 2>&1 || echo "  FALHA terminou com erro" >> "../$S/$1.log"; }; export -f um
{ for t in q k g o c f d h a b e i j l m; do echo "$t|node test.js \"\$FW\" ../base/MSOS.SMS $t"; done
  echo 'capa|node capa.js "$FW"'; echo 'cmp|node cmp.js "$FW"'
  echo 'atualiza-da-publicada|node upd.js pub.mso "$FW"'; echo 'atualiza-da-5|node upd.js ../v5.SMS "$FW"'; echo 'volta-para-a-5|node upd.js "$FW" ../v5.SMS'
} | tr '\n' '\0' | xargs -0 -P "${P:-8}" -I{} bash -c 'IFS="|" read -r n c <<< "$1"; um "$n" "$c"' _ {}
t=0; f=0; for l in $S/*.log; do a=$(grep -c '^  ok  ' $l); b=$(grep -c 'FALHA\|ERRO\|Error:' $l); t=$((t+a)); f=$((f+b)); printf '%-24s %4d ok %3d falhas\n' "$(basename $l .log)" $a $b; done
echo "total: $t ok, $f falhas"; [ $f = 0 ]
