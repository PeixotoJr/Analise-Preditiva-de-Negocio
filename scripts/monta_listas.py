"""Junta os textos de fontes_listas/ com os números de calcula_listas.py. Uso na raiz: python scripts/monta_listas.py
No texto, {{nome}} vira um número inteiro ou um texto; {{nome:2}}, um número com duas casas, no padrão brasileiro."""
import re

from calcula_listas import UNIDADES
from catalogo import RAIZ

INTRO = """<!-- Montado por scripts/monta_listas.py. Não edite aqui: mude fontes_listas/. -->

**Análise Preditiva de Negócios (G504)** · Exercícios formativos, **sem nota**. São questões discursivas, no estilo do ENADE: uma situação, os dados e o que se pede.

Responda por escrito, com frases completas e os cálculos. Só depois abra o padrão de resposta. Cada questão vale 10 pontos, que servem **só para você se corrigir**.

Os dados da Rede Aroeira são sintéticos. As outras empresas são exemplos inventados.
"""


def br(v, casas=0):
    s = f"{v:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    s = re.sub(r"^-(0(?:,0+)?)$", r"\1", s)                   # sem “−0”
    return s.replace("-", "−")


def monta(fonte):
    n = int(re.search(r"lista_(\d+)", fonte.name)[1])
    valores, usados = UNIDADES[n](), set()

    def troca(m):
        usados.add(m[1])
        v = valores[m[1]]
        return v if isinstance(v, str) else br(v, int(m[2] or 0))
    t = re.sub(r"\{\{(\w+)(?::(\d))?\}\}", troca, fonte.read_text(encoding="utf-8"))
    assert "{{" not in t, f"{fonte.name}: marca mal escrita"
    t = re.sub(r"^([a-e]\) .+)\n(?=[a-e]\) )", r"\1  \n", t, flags=re.M)     # quebra de linha entre os itens a), b), c)
    t = re.sub(r"<gabarito>.*?</gabarito>", lambda m: re.sub(r" (?=[b-e]\) )", "\n\n", m[0]), t, flags=re.S)      # um parágrafo por item
    t = t.replace("<gabarito>\n", "<details><summary><b>Padrão de resposta</b></summary>\n\n").replace("\n</gabarito>", "\n\n</details>")
    titulo, corpo = t.split("\n", 1)
    return f"{titulo}\n\n{INTRO}{corpo}", valores, usados


def questoes(texto):
    """[(número, título, encontros, tipo)] de uma lista montada; o portal usa para ligar cada questão ao encontro."""
    r = []
    for num, titulo, enc, tipo in re.findall(r"^### (\d+)\. (.+)\n\*Encontros? ([\d e]+) · [^·]+ · (.+)\*$", texto, flags=re.M):
        r.append((int(num), titulo, [int(e) for e in re.findall(r"\d+", enc)], tipo))
    return r


if __name__ == "__main__":
    (RAIZ / "listas").mkdir(exist_ok=True)
    for f in sorted((RAIZ / "fontes_listas").glob("lista_*.md")):
        t, _, _ = monta(f)
        (RAIZ / "listas" / f.name).write_text(t, encoding="utf-8")
        print(f"listas/{f.name}: {len(questoes(t))} questões")
