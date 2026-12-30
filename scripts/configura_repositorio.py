"""Informa o endereço do repositório no GitHub e refaz o que depende dele: botões do Colab, README e portal.
Uso na raiz, uma vez só: python scripts/configura_repositorio.py usuario/nome"""
import json
import pathlib
import re
import subprocess
import sys

CONFIG = pathlib.Path("site/config.json")


def configura(repo):
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})/[A-Za-z0-9._-]+", repo):
        sys.exit("Use o formato usuario/nome, como em https://github.com/usuario/nome")
    dono, nome = repo.split("/")
    c = json.loads(CONFIG.read_text(encoding="utf-8"))
    c["repositorio"] = repo
    c["endereco"] = f"https://{dono.lower()}.github.io/" + ("" if nome.lower() == f"{dono.lower()}.github.io" else f"{nome}/")
    CONFIG.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return c


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    c = configura(sys.argv[1])
    for s in ("scripts/monta_notebooks.py", "scripts/gera_readme.py", "site/gera_site.py"):
        subprocess.run([sys.executable, s], check=True, stdout=subprocess.DEVNULL)
    print(f"Repositório: https://github.com/{c['repositorio']}\nPortal: {c['endereco']} (depois de publicado)\nNotebooks, README e portal refeitos. Agora faça o commit.")
