"""Fonte única da navegação: junta planejamento/aulas.json com os arquivos que existem no repositório.
Usado por gera_readme.py e pelo portal. Uso na raiz: python scripts/catalogo.py (imprime um resumo)"""
import json
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PASTAS = {1: "unidade_01_crisp_dm", 2: "unidade_02_modelagem_supervisionada",
          3: "unidade_03_aprendizado_nao_supervisionado", 4: "unidade_04_estrategia_implementacao"}


def _um(padrao):
    """Caminho relativo do único arquivo que casa com o padrão, ou None se ainda não existe."""
    achados = sorted(RAIZ.glob(padrao))
    assert len(achados) <= 1, f"mais de um arquivo para {padrao}: {achados}"
    return achados[0].relative_to(RAIZ).as_posix() if achados else None


def laboratorio(cod):
    return _um(f"unidades/*/laboratorios/{'lab_' + cod.replace('-', '').lower() if cod[0] == 'U' else cod.lower()}_*.html")


def notebook(cod):
    return _um(f"unidades/*/notebooks/{cod}_*.ipynb")


def bases_do_codigo(texto):
    return sorted({b for b in re.findall(r"(\w+\.csv)", texto) if (RAIZ / "datasets" / b).exists()})


def bases_por_encontro():
    """Bases lidas pelos códigos dos slides e pelos notebooks de cada encontro."""
    r = {n: set() for n in range(1, 19)}
    r[1].add("clientes_rfv.csv")                                       # gera_encontro01.py
    for f in sorted((RAIZ / "scripts").glob("codigos_unidade*.py")):
        partes = re.split(r"^# %% e(\d+)_\w+\n", f.read_text(encoding="utf-8"), flags=re.M)
        for n, codigo in zip(partes[1::2], partes[2::2]):
            r[int(n)] |= set(bases_do_codigo(codigo))
    for f in (RAIZ / "fontes_notebooks").glob("*.py"):
        r[(int(re.search(r"__N(\d+)", f.name)[1]) + 1) // 2] |= set(bases_do_codigo(f.read_text(encoding="utf-8")))
    return {n: sorted(b) for n, b in r.items()}


def encontros():
    dados = json.loads((RAIZ / "planejamento/aulas.json").read_text(encoding="utf-8"))
    bases, saida = bases_por_encontro(), []
    for n in range(1, 19):
        aulas = [a for a in dados["aulas"] if a["encontro"] == n]
        tex = _um(f"unidades/*/slides/encontro{n:02d}_*.tex")
        titulo = re.search(r"\\dadosencontro\{[^}]*\}\{([^}]*)\}", (RAIZ / tex).read_text(encoding="utf-8"))[1]
        labs = sorted({c for a in aulas for c in a["laboratorios"]}, key=lambda c: (c[0] != "U", c))
        saida.append({
            "id": f"APN-E{n:02d}", "encontro": n, "titulo": titulo, "aulas": aulas, "tex": tex,
            "pdf": _um(f"unidades/*/slides/encontro{n:02d}_*.pdf"),
            "laboratorios": [{"codigo": c, "nome": dados["laboratorios"][c], "arquivo": laboratorio(c)} for c in labs],
            "notebooks": [{"codigo": c, "arquivo": notebook(c)} for a in aulas for c in a["notebooks"]],
            "bases": bases[n], "projeto": [(a["checkpoint"], a["aula"]) for a in aulas if a["checkpoint"]]})
    return saida


if __name__ == "__main__":
    for e in encontros():
        print(e["id"], e["titulo"], "|", ", ".join(x["codigo"] for x in e["laboratorios"] + e["notebooks"]) or "oficina",
              "|", ", ".join(e["bases"]) or "sem base", "|", e["projeto"] or "–", "|", "PDF" if e["pdf"] else "sem PDF")
