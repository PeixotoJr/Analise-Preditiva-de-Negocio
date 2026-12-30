"""Converte fontes_notebooks/*.py em notebooks do Colab. "# %% [markdown]" abre uma célula de texto; "# %%", uma de código.
Uso na raiz: python scripts/monta_notebooks.py [--testar]   (--testar executa cada notebook em uma cópia temporária de datasets/)
Com o repositório informado em site/config.json, cada notebook ganha o botão "Abrir no Colab" e busca a base sozinho."""
import json, pathlib, re, shutil, sys, tempfile, nbformat as nbf
UNIDADES = {"u1": "unidade_01_crisp_dm", "u2": "unidade_02_modelagem_supervisionada", "u3": "unidade_03_aprendizado_nao_supervisionado", "u4": "unidade_04_estrategia_implementacao"}
PEDE = re.compile(r"^( *)if not os\.path\.exists\(arquivo\):.*\n\1    from google\.colab import files\n\1    files\.upload\(\)", re.M)
BUSCA = '''if not os.path.exists(arquivo):          # no Colab, busca a base no repositório da disciplina
    try:
        from urllib.request import urlretrieve
        urlretrieve("{origem}" + arquivo, arquivo)
    except Exception:                    # não achou? pede o arquivo
        from google.colab import files
        files.upload()'''

LICENCA = "Prof. Me. Júlio Peixoto · Universidade de Fortaleza. Texto: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br). Código: MIT."

def repositorio():
    c = pathlib.Path("site/config.json")
    return json.loads(c.read_text(encoding="utf-8"))["repositorio"] if c.exists() else None

def com_busca(codigo, origem):
    """Troca o pedido de arquivo por uma busca no repositório; se falhar, volta a pedir."""
    return PEDE.sub(lambda m: "\n".join(m[1] + l for l in BUSCA.format(origem=origem).split("\n")), codigo)

def monta(f, repo=None):
    unidade, nome = f.stem.split("__"); destino = pathlib.Path("unidades") / UNIDADES[unidade] / "notebooks" / (nome + ".ipynb")
    partes = re.split(r"^# %%(.*)\n", f.read_text(encoding="utf-8"), flags=re.M)[1:]
    nb = nbf.v4.new_notebook(metadata={"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}, "language_info": {"name": "python"}, "colab": {"name": nome + ".ipynb"}})
    for i, (tipo, c) in enumerate(zip(partes[::2], partes[1::2])):
        c = c.strip("\n")
        if "markdown" in tipo:
            c = re.sub(r"^# ?", "", c, flags=re.M)
            if i == 0 and repo: c = f"[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/{repo}/blob/main/{destino.as_posix()})\n\n{c}"
            cel = nbf.v4.new_markdown_cell(c)
        else: cel = nbf.v4.new_code_cell(com_busca(c, f"https://raw.githubusercontent.com/{repo}/main/datasets/") if repo else c)
        cel["id"] = f"c{i:02d}"; nb.cells.append(cel)
    fim = nbf.v4.new_markdown_cell(LICENCA); fim["id"] = "licenca"; nb.cells.append(fim)
    nbf.validate(nb); return nb, destino

if __name__ == "__main__":
    repo = repositorio()
    for f in sorted(pathlib.Path("fontes_notebooks").glob("*.py")):
        nb, destino = monta(f, repo)
        destino.parent.mkdir(parents=True, exist_ok=True); nbf.write(nb, destino); print(destino, len(nb.cells), "células")
        if "--testar" in sys.argv:
            from nbclient import NotebookClient
            with tempfile.TemporaryDirectory() as tmp:            # o que o notebook gravar não fica no repositório
                shutil.copytree("datasets", tmp, dirs_exist_ok=True)
                NotebookClient(nb, timeout=300, resources={"metadata": {"path": tmp}}).execute()
            for c in nb.cells:
                for o in c.get("outputs", []):
                    print("  |", (o.get("text") or o.get("data", {}).get("text/plain", "")).rstrip().replace("\n", "\n  | "))
