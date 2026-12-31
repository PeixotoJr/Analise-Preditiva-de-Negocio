#!/usr/bin/env bash
# Uso (na raiz do repositório): bash scripts/compilar.sh unidades/.../slides/arquivo.tex
set -e
# A saída não pode se chamar $n.out: esse é o arquivo dos marcadores do hyperref
n=$(basename "$1" .tex); mkdir -p build
latexmk -g -pdf -interaction=nonstopmode -halt-on-error -outdir=build -jobname="$n" "$1" > "build/$n.saida.txt" 2>&1
echo "ok: build/$n.pdf"
