"""Classifica cada arquivo antes da publicação e para com erro se houver algo que nunca pode ir para o repositório.
Uso: python scripts/classifica_arquivos.py [PASTA] [--lista]   (--lista mostra todos os arquivos)"""
import collections
import fnmatch
import pathlib
import re
import sys

IGNORAR = {".git", "build", "__pycache__", ".pytest_cache", ".ruff_cache", ".ipynb_checkpoints", "_site"}

# Nunca publicar (padrões de caminho, sem diferenciar maiúsculas)
PROIBIDO = {
    "material do professor": ["*planos_de_aula*", "*diagnostico_fase1*", "*guia_atividade_vivencial*", "*dados_aulas.py"],
    "dados de alunos ou parceiros": ["turmas/*", "notas/*", "entregas_alunos/*", "parceiros/*", "termos_assinados/*", "*matricula*", "*lista_de_presenca*", "*pares_respond*"],
    "chave ou segredo": ["*.env", "*.env.*", "*.pem", "*.key", "*credentials*", "*id_rsa*"],
    "saída de notebook": ["*.joblib", "*.xlsx"],
    "versão antiga": ["*aula18_kmeans*", "*aula18_fontes*", "*_professor.pdf"],
}
# PDFs permitidos: slides deste curso, gráficos gerados e a marca. Qualquer outro pode ser livro ou artigo de terceiros.
PDF_OK = ["unidades/*/slides/encontro[01][0-9]_*.pdf", "unidades/*/slides/dados/grafico_*.pdf", "libs/UNIFOR_Marca_RGB-01.pdf"]
# Só depois da resposta do professor: {motivo: [padrões]}. Vazio desde 30/12/2026, quando ele liberou o Machine Learning Canvas
# e informou que a UNIFOR autoriza publicar a marca e o template.
DECIDIR = {}
EMAIL_OK = {"julio.peixoto@unifor.br"}
TEXTO = {".md", ".py", ".tex", ".html", ".css", ".js", ".json", ".csv", ".txt", ".ipynb", ".yml", ".yaml", ".toml", ".cff", ".bib", ".sh", ".dat", ".cls"}
CONTEUDO = {
    "CPF": re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"),
    "telefone": re.compile(r"\(\d{2}\)\s?9?\d{4}-\d{4}\b"),
    "chave de acesso": re.compile(r"\b(?:ghp_|github_pat_|sk-|AKIA|AIza)[A-Za-z0-9_-]{16,}"),
    "caminho do computador de alguém": re.compile(r"(?:/home/|/Users/|C:\\Users\\)\w+"),
}
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}\b", re.I)


def casa(caminho, padroes):
    return any(fnmatch.fnmatch(caminho.lower(), p.lower()) for p in padroes)


def classifica(raiz):
    """Devolve {caminho: (situação, motivo)}; a situação é "público", "decidir" ou "proibido"."""
    r = {}
    for f in sorted(p for p in pathlib.Path(raiz).rglob("*") if p.is_file()):
        c = f.relative_to(raiz).as_posix()
        if IGNORAR & set(c.split("/")):
            continue
        motivo = next((m for m, ps in PROIBIDO.items() if casa(c, ps)), None)
        if not motivo and f.suffix.lower() == ".pdf" and not casa(c, PDF_OK):
            motivo = "PDF que não é deste curso"
        if not motivo and f.suffix.lower() in TEXTO and f.resolve() != pathlib.Path(__file__).resolve():
            t = f.read_text(encoding="utf-8", errors="replace")
            motivo = next((f"contém {m}" for m, p in CONTEUDO.items() if p.search(t)), None)
            outros = {e.lower() for e in EMAIL.findall(t)} - EMAIL_OK
            if not motivo and outros:
                motivo = f"contém e-mail: {', '.join(sorted(outros))}"
        if motivo:
            r[c] = ("proibido", motivo)
        else:
            d = next((m for m, ps in DECIDIR.items() if casa(c, ps)), None)
            r[c] = ("decidir", d) if d else ("público", "")
    return r


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    r = classifica(args[0] if args else pathlib.Path(__file__).resolve().parent.parent)
    if "--lista" in sys.argv:
        for c, (s, m) in r.items():
            print(f"{s:9s} {c}" + (f"  ({m})" if m else ""))
    print(dict(collections.Counter(s for s, _ in r.values())))
    for c, (s, m) in r.items():
        if s != "público" and "--lista" not in sys.argv:
            print(f"  {s}: {c}  ({m})")
    sys.exit(any(s == "proibido" for s, _ in r.values()))
