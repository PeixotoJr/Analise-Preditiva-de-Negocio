#!/usr/bin/env bash
# Uso (na raiz do repositório): bash scripts/compilar.sh unidades/.../slides/arquivo.tex
set -e
n=$(basename "$1" .tex); mkdir -p build
latexmk -g -pdf -interaction=nonstopmode -halt-on-error -outdir=build -jobname="$n" "$1" > "build/$n.out" 2>&1
echo "ok: build/$n.pdf"
