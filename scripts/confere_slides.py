"""Compila os 18 encontros e confere: erros, citações e referências indefinidas, texto sobre o rodapé e PDF do repositório em dia.
Uso na raiz: python scripts/confere_slides.py [03 09 ...] [--gravar]   (--gravar troca os PDFs do repositório pelos novos)
Requer latexmk, pdflatex, biber e pdfplumber. Compila quatro de cada vez.
O LaTeX avisa de caixas altas (Overfull vbox) em páginas que cabem. Por isso, o que vale é a posição medida do texto."""
import concurrent.futures
import glob
import os
import pathlib
import re
import shutil
import subprocess
import sys

import pdfplumber

RODAPE = 246.0                                            # altura, em pontos, em que começa a faixa do rodapé (página de 255)
LINHA = 247.3                                             # altura das palavras do próprio rodapé


def palavras(pdf):
    """Para cada página, [(y do topo, y da base, palavra)]. Inclui o que caiu fora da folha."""
    with pdfplumber.open(pdf) as d:
        return [[(w["top"], w["bottom"], w["text"]) for w in p.extract_words(use_text_flow=True)] for p in d.pages]


def conteudo(paginas):
    """Texto sem a capa e sem o rodapé, que trazem a data da compilação."""
    return [" ".join(t for a, _, t in p if a < RODAPE) for p in paginas[1:]]


def confere(tex, gravar=False):
    n, falhas = pathlib.Path(tex).stem, []
    r = subprocess.run(["bash", "scripts/compilar.sh", tex], capture_output=True, text=True)
    if r.returncode:
        saida = pathlib.Path(f"build/{n}.saida.txt")
        return n, 0, ["não compila: " + " | ".join(re.findall(r"^! .+|^l\.\d+.+", saida.read_text(errors="replace") if saida.exists() else r.stderr, flags=re.M)[:4])]
    log = pathlib.Path(f"build/{n}.log").read_text(encoding="utf-8", errors="replace").replace("\n", " ")
    falhas += [f"log: {m}" for m in sorted(set(re.findall(r"(?:Citation|Reference) '[^']+' (?:on page \d+ )?undefined|There were undefined \w+|Missing character: (?![^!]*nullfont)[^!]{0,60}", log)))]
    novas = palavras(f"build/{n}.pdf")
    for i, p in enumerate(novas, 1):
        sobre = [t for a, b, t in p if b > RODAPE + .5 and abs(a - LINHA) > .3]
        falhas += [f"página {i}: texto sobre o rodapé ou fora da página: {' '.join(sobre)[:80]}"] if sobre else []
    pronto = str(pathlib.Path(tex).with_suffix(".pdf"))
    if gravar:
        shutil.copy(f"build/{n}.pdf", pronto)
    elif not os.path.exists(pronto):
        falhas.append("falta o PDF no repositório")
    else:
        a, b = conteudo(palavras(pronto)), conteudo(novas)
        dif = [i + 2 for i, (x, y) in enumerate(zip(a, b)) if x != y]
        if len(a) != len(b) or dif:
            falhas.append(f"o PDF do repositório está desatualizado ({len(a) + 1} × {len(b) + 1} páginas; diferem: {dif[:8]}). Rode com --gravar")
    return n, len(novas), falhas


if __name__ == "__main__":
    quais = [a for a in sys.argv[1:] if not a.startswith("--")]
    texs = sorted(t for t in glob.glob("unidades/*/slides/encontro*.tex") if not quais or re.search(r"encontro(\d+)", t)[1] in [q.zfill(2) for q in quais])
    ruins = 0
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        for n, pag, falhas in ex.map(lambda t: confere(t, "--gravar" in sys.argv), texs):
            print(f"{'FALHA' if falhas else 'ok':6s}{n}: {pag} páginas", flush=True)
            for f in falhas:
                print("      ", f)
            ruins += bool(falhas)
    print(f"\n{len(texs)} encontros, {ruins} com falha")
    sys.exit(ruins > 0 or not texs)
