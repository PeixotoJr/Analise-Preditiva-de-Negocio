"""Monta os laboratórios HTML: junta o texto de fontes_lab/ com o estilo e as funções de comum/laboratorio/ e os dados de fontes_lab/dados/.
Cada resultado é um arquivo único, que abre sem internet. Uso na raiz: python scripts/monta_laboratorios.py"""
import pathlib, re
UNIDADES = {"u1": "unidade_01_crisp_dm", "u2": "unidade_02_modelagem_supervisionada", "u3": "unidade_03_aprendizado_nao_supervisionado", "u4": "unidade_04_estrategia_implementacao"}
ler = lambda p: pathlib.Path(p).read_text(encoding="utf-8")
LICENCA = '<p>Texto: <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br">CC BY-NC-SA 4.0</a>. Código: MIT.</p>'
css, js = ler("comum/laboratorio/lab.css"), ler("comum/laboratorio/lab.js")
for f in sorted(pathlib.Path("fontes_lab").glob("*.html")):
    unidade, nome = f.name.split("__")                       # u1__nome.html -> laboratorios/nome.html
    t = ler(f).replace("/*LAB_CSS*/", css).replace("/*LAB_JS*/", js)
    t = re.sub(r"/\*DADOS (\w+)\*/", lambda m: ler(f"fontes_lab/dados/{m[1]}.json"), t)   # bases já calculadas em Python
    t = t.replace("</footer>", LICENCA + "</footer>")
    assert not re.search(r'(src|href)="https?://[^"]+\.(js|css)', t), "não use arquivos da internet"
    destino = pathlib.Path("unidades") / UNIDADES[unidade] / "laboratorios" / nome
    destino.parent.mkdir(parents=True, exist_ok=True); destino.write_text(t, encoding="utf-8"); print(destino)
