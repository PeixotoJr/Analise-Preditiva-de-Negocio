"""Gera o portal da disciplina em _site/. Uso na raiz: python site/gera_site.py [--saida PASTA]
Fonte única: scripts/catalogo.py (planejamento/aulas.json + arquivos do repositório). Configuração: site/config.json."""
import html
import json
import pathlib
import re
import shutil
import sys

import markdown

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
from catalogo import encontros  # noqa: E402
from classifica_arquivos import classifica  # noqa: E402
from gera_dicionario import B as BASES  # noqa: E402
from monta_listas import questoes  # noqa: E402

UNIDADES = {1: ("I", "Fundamentos e CRISP-DM", "1 a 4", 8), 2: ("II", "Modelagem supervisionada", "5 a 15", 22),
            3: ("III", "Aprendizado não supervisionado", "16 a 26", 22), 4: ("IV", "Estratégia e implementação", "27 a 36", 20)}
TECNICA = {"01.01": "Problema e CRISP-DM", "01.02": "Problema e CRISP-DM", "01.03": "Problema e CRISP-DM", "01.04": "Problema e CRISP-DM", "02.01": "Regressão", "02.02": "Séries temporais",
           "02.03": "Classificação", "02.04": "Seleção de modelos", "03.01": "Distâncias e escala", "03.02": "Agrupamento", "03.03": "PCA", "03.04": "Anomalias e associação", "04.01": "Valor da decisão", "04.03": "Uso e monitoramento", "04.04": "Ética e privacidade"}
MENU = [("plano.html", "Plano"), ("encontros/index.html", "Encontros"), ("laboratorios/index.html", "Laboratórios"), ("notebooks/index.html", "Notebooks"), ("dados.html", "Dados"),
        ("listas/index.html", "Listas"), ("projeto/index.html", "Projeto"), ("referencias.html", "Referências")]
PREPARO = '<span>em preparação</span>'
e = html.escape


def ler(p):
    return (RAIZ / p).read_text(encoding="utf-8")


def inline(t):
    """Markdown curto, sem o <p> em volta."""
    return re.sub(r"^<p>|</p>$", "", markdown.markdown(t))


def ancora(t, _=None):
    return re.sub(r"[^\w\- ]", "", t.lower()).strip().replace(" ", "-")


def numero(v):
    return f"{v:,}".replace(",", ".")


class Site:
    def __init__(s, saida, config=None):
        s.saida, s.cfg = pathlib.Path(saida), {**json.loads(ler("site/config.json")), **(config or {})}
        s.es, s.publicos = encontros(), {c for c, (sit, _) in classifica(RAIZ).items() if sit == "público"}
        s.copias = {}                                                        # arquivo do repositório -> caminho no portal
        s.listas = {}
        for f in sorted((RAIZ / "listas").glob("lista_*.md")):
            t = f.read_text(encoding="utf-8")
            n = int(f.name[6:8])
            s.listas[n] = dict(texto=t, titulo=re.sub(r"^# Lista \w+ – ", "", t.split("\n")[0]), questoes=questoes(t), pagina=f"listas/lista-{n}.html")

    # ---------- arquivos
    def arquivo(s, origem, pasta):
        """Copia um arquivo público para o portal e devolve o caminho; None se ainda não pode ser publicado."""
        if not origem or origem not in s.publicos:
            return None
        s.copias[origem] = f"{pasta}/{pathlib.Path(origem).name}"
        return s.copias[origem]

    def grava(s, caminho, texto):
        d = s.saida / caminho
        d.parent.mkdir(parents=True, exist_ok=True)
        d.write_text(texto, encoding="utf-8")

    # ---------- moldura
    def linha(s, r, atual=None):
        o = []
        for u, (rom, nome, *_) in UNIDADES.items():
            cel = []
            for x in s.es:
                if x["aulas"][0]["unidade"] != u:
                    continue
                marcos = [m for m, _ in x["projeto"]]
                curto = "Final" if "Entrega final" in marcos else (marcos[0] if marcos else "")
                rotulo = f"Encontro {x['encontro']}: {x['titulo']}" + (f". Projeto: {', '.join(marcos)}" if marcos else "")
                cur = ' aria-current="page"' if x["encontro"] == atual else ""
                cel.append(f'<li><a href="{r}encontros/{x["encontro"]:02d}.html" aria-label="{e(rotulo)}" title="{e(x["titulo"])}"{cur}>{x["encontro"]}</a>' + (f'<small aria-hidden="true">{curto}</small>' if curto else "") + "</li>")
            o.append(f'<li><span>{rom}. {nome}</span><ol>{"".join(cel)}</ol></li>')
        return f'<nav aria-label="Encontros do semestre"><ol class="linha">{"".join(o)}</ol></nav>'

    def pagina(s, caminho, titulo, corpo, onde="", resumo="", atual=None, linha=False, classe="", descricao=""):
        r = "../" * caminho.count("/")
        def marca(a):
            return ' aria-current="page"' if a == caminho else ' aria-current="true"' if "/" in a and a.split("/")[0] == caminho.split("/")[0] else ""
        menu = "".join(f'<li><a href="{r}{a}"{marca(a)}>{n}</a></li>' for a, n in MENU)
        lic = e(s.cfg["licenca"])
        for nome, url in (("CC BY-NC-SA 4.0", "by-nc-sa"), ("CC BY-SA 4.0", "by-sa")):
            lic = lic.replace(nome, f'<a href="https://creativecommons.org/licenses/{url}/4.0/deed.pt-br">{nome}</a>')
        repo = f' <a href="https://github.com/{e(s.cfg["repositorio"])}">Ver o repositório no GitHub</a>.' if s.cfg["repositorio"] else ""
        s.grava(caminho, f"""<!DOCTYPE html>
<html lang="pt-BR">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}{'' if caminho == 'index.html' else ' · Análise Preditiva de Negócios'}</title>
<meta name="description" content="{e(descricao or re.sub('<[^>]+>', '', resumo) or titulo)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%23132190'/%3E%3Cpath d='M2 12l4-4 3 2 5-7' fill='none' stroke='%2387b7fe' stroke-width='2'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{r}estilo.css"></head>
<body{f' class="{classe}"' if classe else ''}>
<a class="pula" href="#conteudo">Ir para o conteúdo</a>
<header class="topo"><div class="eixo">
<nav class="menu" aria-label="Principal"><a class="nome" href="{r}index.html">Análise Preditiva de Negócios</a><ul>{menu}</ul></nav>
<div class="titulo">{f'<p class="onde">{onde}</p>' if onde else ''}<h1>{titulo if caminho != 'index.html' else 'Como transformar dados em modelos preditivos capazes de resolver problemas reais de negócios?'}</h1>{f'<p>{resumo}</p>' if resumo else ''}</div>
{s.linha(r, atual) if linha else ''}</div></header>
<main id="conteudo" class="eixo">
{corpo}
</main>
<footer><div class="eixo"><p>Apoio: <a href="{r}apoio/perguntas.html">perguntas frequentes</a>, <a href="{r}apoio/notacao.html">notação</a> e <a href="{r}apoio/convencoes.html">convenções de cálculo</a>.</p>
<p>Análise Preditiva de Negócios (G504) · Universidade de Fortaleza · Prof. Me. Júlio Peixoto</p>
<p>A Rede Aroeira é uma empresa fictícia, e todas as bases são sintéticas. Este portal não coleta dados de quem o visita. {lic}{repo}</p></div></footer>
</body></html>
""")

    # ---------- peças
    def item_lab(s, cod, r, com_encontros=True):
        m = s.labs[cod]
        a = m["portal"]
        onde = "Encontros " if len(m["encontros"]) > 1 else "Encontro "
        enc = f'<span class="o">{onde}{", ".join(f"""<a href="{r}encontros/{n:02d}.html">{n}</a>""" for n in m["encontros"])}</span>' if com_encontros else ""
        nome = f'<a class="t" href="{r}{a}">{e(m["pergunta"])}</a>' if a else f'<span class="t">{e(m["pergunta"])}</span>'
        return f'<li><b class="cod">{cod}</b><div>{nome}<span class="o">{e(m["nome"])}</span>{enc}</div><div class="acoes">{f"""<a href="{r}{a}" download aria-label="Baixar o laboratório {cod}">Baixar</a>""" if a else PREPARO}</div></li>'

    def item_nb(s, cod, r, com_encontros=True):
        m = s.nbs[cod]
        acoes = ""
        if s.cfg["repositorio"]:
            acoes += f'<a href="https://colab.research.google.com/github/{e(s.cfg["repositorio"])}/blob/main/{m["arquivo"]}" aria-label="Abrir no Colab o notebook {cod}">Abrir no Colab</a>'
        acoes += f'<a href="{r}{m["portal"]}" download aria-label="Baixar o notebook {cod}">Baixar</a>'
        bases = ", ".join(f'<a href="{r}dados/{b}" download>{b}</a>' for b in m["bases"])
        enc = f'<span class="o">Encontro <a href="{r}encontros/{m["encontro"]:02d}.html">{m["encontro"]}</a>, aula {int(cod[1:])}</span>' if com_encontros else ""
        return f'<li><b class="cod">{cod}</b><div><span class="t">{inline(m["titulo"])}</span><span class="o">{inline(m["pergunta"])}</span><span class="o">Base: {bases}</span>{enc}</div><div class="acoes">{acoes}</div></li>'

    def texto(s, md, r, larga=False):
        """Markdown do repositório -> HTML do portal, com links, fórmulas e tabelas acessíveis."""
        md = re.sub(r"<!--.*?-->\n*", "", md, flags=re.S)
        if "$$" in md or re.search(r"\$[^$\s][^$\n]*\$", md) and "# Notação" in md:
            from latex2mathml.converter import convert
            md = re.sub(r"\$\$(.+?)\$\$", lambda m: "\n\n" + "\n".join(convert(p.strip(), display="block").replace("<math ", '<math tabindex="0" ', 1) for p in re.split(r"\\qquad", m[1])) + "\n\n", md, flags=re.S)
            md = re.sub(r"\$([^$\s](?:[^$\n]*[^$\s])?)\$", lambda m: convert(m[1]), md)
        md = md.replace("<details>", '<details markdown="1">').replace("- [ ] ", "- ☐ ")
        h = markdown.markdown(md, extensions=["tables", "md_in_html", "sane_lists", "toc"], extension_configs={"toc": {"slugify": ancora}})
        h = re.sub(r"<ul>(?=\s*<li>☐)", '<ul class="caixa">', h)
        h = re.sub(r'style="text-align: (\w+);"', r'align="\1"', h)
        h = re.sub(r"<th([^>]*)></th>", r"<td\1></td>", h)                   # canto vazio não é cabeçalho
        n = iter(range(1, 999))
        h = h.replace("<table>", "\0").split("\0")
        h = h[0] + "".join(f'<div class="rolo{" larga" if larga else ""}" tabindex="0" role="region" aria-label="Tabela {next(n)}"><table>{p.replace("</table>", "</table></div>", 1)}' for p in h[1:])

        def destino(m):
            alvo = m[1]
            if alvo.startswith(("http", "#", "mailto")):
                return m[0]
            nome, _, anc = pathlib.PurePosixPath(alvo).name.partition("#")
            assert nome in s.paginas, f"link sem página no portal: {alvo}"
            return f'href="{r}{s.paginas[nome]}{"#" + anc if anc else ""}"'
        h = re.sub(r'href="([^"]+)"', destino, h)

        def citado(m):
            nome = pathlib.PurePosixPath(m[1]).name
            alvo = s.paginas.get(nome) or next((d for o, d in s.copias.items() if o.endswith("/" + nome)), None)
            return f'<a href="{r}{alvo}">{ {"roteiro_otimizado.md": "roteiro", "rubrica_avaliacao.md": "rubrica", "checkpoints.md": "checkpoints", "bibliografia.md": "página de referências"}.get(nome, nome) }</a>' if alvo else m[0]
        return re.sub(r"<code>([\w/\-]+\.(?:md|docx|csv))</code>", citado, h)

    # ---------- páginas
    def gera(s):
        if s.saida.exists():
            shutil.rmtree(s.saida)
        s.paginas = {"machine_learning_canvas.md": "projeto/canvas.html", "dicionario-de-dados.md": "dados.html", "roteiro_otimizado.md": "projeto/roteiro.html", "checkpoints.md": "projeto/checkpoints.html", "rubrica_avaliacao.md": "projeto/rubrica.html", "bibliografia.md": "referencias.html",
                     "convencoes-de-calculo.md": "apoio/convencoes.html", "notacao.md": "apoio/notacao.html", "faq.md": "apoio/perguntas.html"}
        for b in BASES:
            s.arquivo(f"datasets/{b}.csv", "dados")
        for m in ("modelo_relatorio", "modelo_formularios", "modelo_canvas"):
            s.arquivo(f"atividade_vivencial/modelos_entrega/{m}.docx", "projeto")
        s.labs, s.nbs = {}, {}
        for x in s.es:
            x["pdf_portal"] = s.arquivo(x["pdf"], "slides")
            for m in x["laboratorios"]:
                g = s.labs.setdefault(m["codigo"], {**m, "encontros": [], "tecnicas": [], "pergunta": html.unescape(re.search(r"<h1>(.*?)</h1>", ler(m["arquivo"]))[1]), "portal": s.arquivo(m["arquivo"], "laboratorios")})
                g["encontros"].append(x["encontro"])
                for a in x["aulas"]:
                    if m["codigo"] in a["laboratorios"]:
                        g["tecnicas"] = list(dict.fromkeys(g["tecnicas"] + [TECNICA[t] for t in a["topicos"]]))
            for m in x["notebooks"]:
                md = "".join(json.loads(ler(m["arquivo"]))["cells"][0]["source"])
                perg = re.search(r"\*\*Pergunta de negócio:\*\* (.+)", md)
                s.nbs[m["codigo"]] = {**m, "encontro": x["encontro"], "titulo": re.search(r"^# N\d+ – (.+)", md, flags=re.M)[1], "pergunta": perg[1][0].upper() + perg[1][1:] if perg else "A base do grupo existe, abre e serve para o projeto?",
                                      "bases": sorted(b for b in set(re.findall(r"\w+\.csv", ler(m["arquivo"]))) if b[:-4] in BASES), "portal": s.arquivo(m["arquivo"], "notebooks")}
        s.inicio()
        s.plano()
        for x in s.es:
            s.encontro(x)
        s.indices()
        s.dados()
        s.projeto()
        s.textos()
        shutil.copy(RAIZ / "site/estilo.css", s.saida)
        (s.saida / ".nojekyll").write_text("")
        for o, d in s.copias.items():
            (s.saida / d).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(RAIZ / o, s.saida / d)
        for cod, m in s.labs.items():
            if m["portal"]:
                s.volta(s.saida / m["portal"], cod, m)
        return s

    def volta(s, f, cod, m):
        """Faixa de volta ao portal, só na cópia publicada do laboratório."""
        nbs = [n for n, k in s.nbs.items() if k["encontro"] in m["encontros"] and int(n[1:]) in {a["aula"] for x in s.es for a in x["aulas"] if cod in a["laboratorios"]}]
        elos = ['<a href="../index.html">Portal da disciplina</a>'] + [f'<a href="../encontros/{n:02d}.html">Encontro {n}</a>' for n in m["encontros"]]
        elos += [f'<a href="../{s.nbs[n]["portal"]}" download>Baixar notebook {n}</a>' for n in nbs]
        estilo = "<style>.volta{display:flex;flex-wrap:wrap;gap:0 22px;padding:4px max(5vw,16px);font-size:15px;background:#fff}nav.volta a{color:#132190;border:0;padding:8px 0;text-decoration:underline;text-underline-offset:3px}</style>"
        t = f.read_text(encoding="utf-8")
        assert t.count("</head>") == 1 and len(re.findall(r"<body[^>]*>", t)) == 1
        t = t.replace("</head>", estilo + "</head>")
        f.write_text(re.sub(r"(<body[^>]*>)", lambda k: k[1] + f'\n<nav class="volta naoimprime" aria-label="Portal">{"".join(elos)}</nav>', t), encoding="utf-8")

    def inicio(s):
        un = "".join(f'<tr><th scope="row">{r}. {n}</th><td>{a}</td><td class="n">{h}</td><td><a href="{s.listas[u]["pagina"]}">Lista {r}</a></td></tr>' for u, (r, n, a, h) in UNIDADES.items())
        s.pagina("index.html", "Análise Preditiva de Negócios", f"""
<section><h2>Quatro jeitos de estudar o mesmo assunto</h2>
<p>Slide, laboratório e notebook usam o mesmo problema, os mesmos dados e a mesma notação.</p>
<ul class="lista">
<li><b class="cod">Slides</b><div><a class="t" href="encontros/index.html">Entender a ideia</a><span class="o">Um PDF por encontro, com exercícios resolvidos.</span></div></li>
<li><b class="cod">HTML</b><div><a class="t" href="laboratorios/index.html">Experimentar sem código</a><span class="o">Mexa nos controles e veja o que muda. Funciona no celular e sem internet.</span></div></li>
<li><b class="cod">Python</b><div><a class="t" href="notebooks/index.html">Usar com dados</a><span class="o">O código está pronto. Você altera poucas linhas e interpreta o resultado.</span></div></li>
<li><b class="cod">Papel</b><div><a class="t" href="listas/index.html">Treinar</a><span class="o">{sum(len(x["questoes"]) for x in s.listas.values())} questões discursivas, no estilo do ENADE, com padrão de resposta e sem nota.</span></div></li>
</ul></section>
<section><h2>Primeira vez aqui?</h2>
<ol><li>Leia o <a href="projeto/roteiro.html">roteiro do projeto</a>. Ele vale toda a nota.</li>
<li>Abra o laboratório <a href="{s.labs["U1-A"]["portal"]}">{s.labs["U1-A"]["pergunta"]}</a> e descubra quanto vale uma previsão.</li>
<li>Faça o notebook <a href="encontros/01.html">N02</a>, o primeiro contato com Python. Não é preciso saber programar.</li></ol>
<p>Travou? Veja as <a href="apoio/perguntas.html">perguntas frequentes</a>.</p></section>
<section><h2>As quatro unidades</h2><div class="rolo" tabindex="0" role="region" aria-label="Unidades"><table><thead><tr><th>Unidade</th><th>Aulas</th><th class="n">Horas</th><th>Exercícios</th></tr></thead><tbody>{un}</tbody></table></div></section>
""", resumo="Slides, laboratórios interativos, notebooks em Python e exercícios da disciplina. Escolha um encontro para começar.", linha=True, classe="inicio",
                 descricao="Do problema à decisão: formular, modelar, avaliar e implementar. Material da disciplina G504, Universidade de Fortaleza.")

    @staticmethod
    def entrega(x, aula):
        """Texto do entregável, sem o rótulo **CPn**: do começo."""
        t = re.sub(r"^\*\*[^*]+\*\*: ?", "", next(a["entregavel"] for a in x["aulas"] if a["aula"] == aula))
        return t[0].upper() + t[1:]

    def plano(s):
        cron = "".join(f'<tr><td class="n">{x["encontro"]}</td><td>{x["aulas"][0]["aula"]} e {x["aulas"][1]["aula"]}</td><td><a href="encontros/{x["encontro"]:02d}.html">{e(x["titulo"])}</a></td><td>{", ".join(m for m, _ in x["projeto"])}</td></tr>' for x in s.es)
        s.pagina("plano.html", "Plano e cronograma", f"""
<section><h2>O que você vai saber fazer</h2><p>Formular um problema, preparar os dados, escolher e avaliar uma técnica e recomendar uma decisão. O fio condutor é o CRISP-DM: negócio, dados, preparação, modelagem, avaliação e implementação.</p>
<p><strong>Pré-requisitos:</strong> média, desvio-padrão, correlação e leitura de gráficos. Não é preciso saber Python.</p></section>
<section><h2>Avaliação</h2><p>A nota é única (AV3) e vem do <a href="projeto/index.html">projeto em grupo</a>. Exercícios e listas não valem nota.</p>
<div class="rolo" tabindex="0" role="region" aria-label="Composição da nota"><table><thead><tr><th>Parte</th><th class="n">Peso</th></tr></thead><tbody><tr><td>Relatório técnico e Machine Learning Canvas</td><td class="n">60%</td></tr><tr><td>Vídeo de apresentação</td><td class="n">30%</td></tr><tr><td>Participação: checkpoints, atividades e avaliação entre pares</td><td class="n">10%</td></tr></tbody></table></div>
<p>Para ser aprovado: nota mínima de 6,0 e presença em pelo menos 75% das aulas, ou 27 das 36.</p></section>
<section><h2>Cronograma</h2><p>São 72 horas, em 36 aulas agrupadas em 18 encontros.</p>
<div class="rolo" tabindex="0" role="region" aria-label="Cronograma"><table><thead><tr><th class="n">Encontro</th><th>Aulas</th><th>Tema</th><th>Entrega do projeto</th></tr></thead><tbody>{cron}</tbody></table></div></section>
""", resumo="72 horas, 18 encontros e um projeto com um problema real.")

    def encontro(s, x):
        n, r = x["encontro"], "../"
        aulas = "".join(f'<div><h3>Aula {a["aula"]}. {inline(a["tema"])}</h3><ul>{"".join(f"<li>{inline(o)}</li>" for o in a["objetivos"])}</ul></div>' for a in x["aulas"])
        slides = f'<li><b class="cod">Slides</b><div><a class="t" href="{r}{x["pdf_portal"]}">{e(x["titulo"])}</a><span class="o">PDF</span></div><div class="acoes"><a href="{r}{x["pdf_portal"]}" download aria-label="Baixar os slides do encontro {n}">Baixar</a></div></li>'
        mat = slides + "".join(s.item_lab(m["codigo"], r, False) for m in x["laboratorios"]) + "".join(s.item_nb(m["codigo"], r, False) for m in x["notebooks"])
        oficina = "" if x["laboratorios"] or x["notebooks"] else "<p>Este encontro é uma oficina em sala, sem laboratório nem notebook.</p>"
        usadas = [b for b in x["bases"] if b not in {k for m in x["notebooks"] for k in s.nbs[m["codigo"]]["bases"]}]
        extra = f'<p>Os slides também usam {", ".join(f"""<a href="{r}dados/{b}" download>{b}</a>""" for b in usadas)}. As colunas estão na <a href="{r}dados.html">página de dados</a>.</p>' if usadas else ""
        qs = [(k, q) for k, v in s.listas.items() for q in v["questoes"] if n in q[2]]
        ex = "".join(f'<li><a href="{r}{s.listas[k]["pagina"]}#q{q[0]}">Lista {UNIDADES[k][0]}, questão {q[0]}. {e(q[1])}</a> · {e(q[3])}</li>' for k, q in qs)
        proj = "".join(f'<li><strong>Aula {a["aula"]}.</strong> {inline(a["projeto"])}.</li>' for a in x["aulas"])
        marcos = "".join(f'<p><strong>{m}, na aula {k}.</strong> {inline(s.entrega(x, k))}.</p>' for m, k in x["projeto"])
        leit = "".join(f"<li>{e(t)}</li>" for t in dict.fromkeys(t for a in x["aulas"] for t in a["leituras"]))
        ant = f'<a href="{n - 1:02d}.html">Encontro {n - 1}: {e(s.es[n - 2]["titulo"])}</a>' if n > 1 else ""
        prox = f'<a href="{n + 1:02d}.html">Encontro {n + 1}: {e(s.es[n]["titulo"])}</a>' if n < 18 else ""
        us = [UNIDADES[u][0] for u in dict.fromkeys(a["unidade"] for a in x["aulas"])]
        s.pagina(f"encontros/{n:02d}.html", x["titulo"], f"""
<section><h2>O que você vai aprender</h2><div class="dois">{aulas}</div></section>
<section><h2>Materiais</h2>{oficina}<ul class="lista">{mat}</ul>{extra}</section>
<section><h2>Exercícios</h2><ul>{ex}</ul></section>
<section><h2>No projeto do grupo</h2>{f'<div class="nota">{marcos}<p>Confira a <a href="../projeto/checkpoints.html">lista de verificação</a> antes de entregar.</p></div>' if marcos else ''}<ul>{proj}</ul></section>
<section><h2>Para ler mais</h2><ul>{leit}</ul><p>As obras completas estão nas <a href="../referencias.html">referências</a>.</p></section>
<nav class="anda" aria-label="Encontro anterior e próximo">{ant}{prox}</nav>
""", onde=f'Encontro {n} · Aulas {x["aulas"][0]["aula"]} e {x["aulas"][1]["aula"]} · Unidade{"s" if len(us) > 1 else ""} {" e ".join(us)}', atual=n, linha=True, descricao=f'Encontro {n}: ' + "; ".join(re.sub(r"[*]", "", a["tema"]) for a in x["aulas"]))

    def indices(s):
        blocos = ""
        for u, (rom, nome, *_) in UNIDADES.items():
            it = "".join(f'<li><b class="cod">{x["encontro"]}</b><div><a class="t" href="{x["encontro"]:02d}.html">{e(x["titulo"])}</a><span class="o">{"; ".join(inline(a["tema"]) for a in x["aulas"])}</span></div><div class="acoes">{"".join(f"<span>{m}</span>" for m, _ in x["projeto"])}</div></li>' for x in s.es if x["aulas"][0]["unidade"] == u)
            blocos += f'<section><h2>Unidade {rom}. {nome}</h2><ul class="lista">{it}</ul></section>'
        s.pagina("encontros/index.html", "Encontros", blocos, resumo="Cada encontro reúne duas aulas, com slides, laboratórios, notebooks e exercícios.")
        un_lab = {c: min(a["unidade"] for x in s.es for a in x["aulas"] if c in a["laboratorios"]) for c in s.labs}
        ordem = sorted(s.labs, key=lambda c: (c[0] != "U", c))
        blocos = "".join(f'<section><h2>Unidade {UNIDADES[u][0]}. {UNIDADES[u][1]}</h2><ul class="lista">{"".join(s.item_lab(c, "../") for c in ordem if un_lab[c] == u)}</ul></section>' for u in UNIDADES if u in un_lab.values())
        tec = {}
        for c in ordem:
            for t in s.labs[c]["tecnicas"]:
                tec.setdefault(t, []).append(c)
        linhas = "".join(f'<tr><th scope="row">{t}</th><td>{"; ".join((f"""<a href="../{s.labs[c]["portal"]}">{c}</a>""" if s.labs[c]["portal"] else c) + " " + e(s.labs[c]["nome"]) for c in cs)}</td></tr>' for t, cs in tec.items())
        s.pagina("laboratorios/index.html", "Laboratórios", blocos + f'<section><h2>Por técnica</h2><div class="rolo" tabindex="0" role="region" aria-label="Laboratórios por técnica"><table><thead><tr><th>Técnica</th><th>Laboratórios</th></tr></thead><tbody>{linhas}</tbody></table></div></section>',
                 resumo="Abrem no navegador, sem instalar nada e sem conta. O que você digita fica só no seu aparelho.")
        como = """<section class="nota"><h2>Como abrir</h2><ol><li>Baixe o notebook e a base indicada.</li><li>Entre no <a href="https://colab.research.google.com/">Google Colab</a> com uma conta Google e envie o notebook.</li><li>Execute as células na ordem. Quando o Colab pedir, envie a base.</li></ol><p>Só mexa nas linhas marcadas com <strong>Altere aqui</strong>. As respostas ficam no fim, recolhidas.</p></section>"""
        if s.cfg["repositorio"]:
            como = como.replace("<li>Baixe o notebook e a base indicada.</li><li>Entre no", "<li>Clique em <strong>Abrir no Colab</strong>.</li><li>Entre no").replace(" e envie o notebook.", ", se ele pedir.").replace("Quando o Colab pedir, envie a base.", "A base é carregada sozinha.")
        blocos = "".join(f'<section><h2>Unidade {UNIDADES[u][0]}. {UNIDADES[u][1]}</h2><ul class="lista">{"".join(s.item_nb(c, "../") for c in s.nbs if next(a["unidade"] for x in s.es for a in x["aulas"] if c in a["notebooks"]) == u)}</ul></section>' for u in UNIDADES)
        s.pagina("notebooks/index.html", "Notebooks", como + blocos, resumo="Python com código pronto, em três níveis: executar, modificar e desafio.")
        it = ""
        for u, v in s.listas.items():
            it += f'<li><b class="cod">Lista {UNIDADES[u][0]}</b><div><a class="t" href="lista-{u}.html">{e(v["titulo"])}</a><span class="o">{len(v["questoes"])} questões, dos encontros {min(min(q[2]) for q in v["questoes"])} a {max(max(q[2]) for q in v["questoes"])}</span></div></li>'
            corpo = re.sub(r"^# .+\n", "", v["texto"])
            corpo = s.texto(corpo, "../")
            corpo = re.sub(r'<h3 id="[^"]*">(\d+)\. ', r'<h2 class="q" id="q\1">\1. ', corpo).replace("</h3>", "</h2>")
            corpo = re.sub(r"<em>(Encontros?) ([\d e]+) ·", lambda m: f"<em>{m[1]} " + re.sub(r"\d+", lambda k: f'<a href="../encontros/{int(k[0]):02d}.html">{k[0]}</a>', m[2]) + " ·", corpo)
            sumario = "".join(f'<li><a href="#q{q[0]}">{e(q[1])}</a></li>' for q in v["questoes"])
            s.pagina(v["pagina"], v["titulo"], f'<nav aria-label="Questões"><ol class="sumario">{sumario}</ol></nav><div class="texto">{corpo}</div>', onde=f"Lista {UNIDADES[u][0]}", resumo="Questões discursivas, no estilo do ENADE. Escreva a sua resposta e só depois abra o padrão de resposta. Ao imprimir, os que estiverem fechados não saem.")
        s.pagina("listas/index.html", "Listas de exercícios", f'<section><ul class="lista">{it}</ul></section><section><h2>Como responder</h2><ol><li>Leia a situação e os dados até o fim.</li><li>Observe o verbo de cada item: calcular, explicar, avaliar ou propor pedem respostas diferentes.</li><li>Escreva frases completas e mostre os cálculos.</li><li>Abra o padrão de resposta e some os seus pontos. Eles não contam na nota da disciplina.</li></ol></section><section><h2>Tipos de questão</h2><ul><li><strong>Conta à mão:</strong> números pequenos, para entender a fórmula.</li><li><strong>Leitura de resultado:</strong> o que a tabela quer dizer?</li><li><strong>Decisão de negócio:</strong> o que você faria na segunda-feira?</li><li><strong>Projeto:</strong> a mesma ideia, no problema do seu grupo.</li></ul></section>', resumo="Uma lista por unidade, com questões discursivas no estilo do ENADE e padrão de resposta. Sem nota.")

    def dados(s):
        import pandas as pd
        from gera_dicionario import valores
        uso = {b: [x["encontro"] for x in s.es if f"{b}.csv" in x["bases"]] for b in BASES}
        ind = "".join(f'<li><a href="#{b}">{b}.csv</a></li>' for b in BASES)
        o = ""
        for b, (lin, _, obs, cols) in BASES.items():
            d = pd.read_csv(RAIZ / "datasets" / f"{b}.csv")
            tab = "".join(f'<tr><td><code>{c}</code></td><td>{inline(t)}</td><td>{inline(valores(d[c]))}</td><td class="n">{int(d[c].isna().sum())}</td></tr>' for c, t in cols.items())
            enc = ", ".join(f'<a href="encontros/{n:02d}.html">{n}</a>' for n in uso[b])
            o += f'<section id="{b}"><h2>{b}.csv</h2><p>{numero(len(d))} linhas. Cada uma é {inline(lin)}. {inline(obs)}</p><p><a href="dados/{b}.csv" download>Baixar {b}.csv</a> · Encontros {enc}</p><div class="rolo" tabindex="0" role="region" aria-label="Colunas de {b}.csv"><table><thead><tr><th>Coluna</th><th>O que é</th><th>Valores</th><th class="n">Vazios</th></tr></thead><tbody>{tab}</tbody></table></div></section>'
        s.pagina("dados.html", "Dados", f'<section class="nota"><p><strong>Todas as bases são sintéticas.</strong> Foram sorteadas por computador para as aulas. Não use estes números como fatos sobre o mercado, o Ceará ou qualquer empresa. Os 184 municípios também são inventados.</p><p>Os arquivos usam vírgula para separar as colunas e <strong>ponto</strong> nos decimais.</p></section><section><h2>As {len(BASES)} bases</h2><ul class="sumario">{ind}</ul></section><div class="texto">{o}</div>',
                 resumo="O que há em cada base, coluna por coluna, e o arquivo para baixar.")

    def projeto(s):
        fases = dict(re.findall(r"^### (CP\d|Entrega final)(?: – (.+))?$", ler("atividade_vivencial/checkpoints.md"), flags=re.M))
        marcos = ""
        for x in s.es:
            for m, a in x["projeto"]:
                marcos += f'<li><strong>{m}</strong><div>{f"""<p class="q">{e(fases[m])}</p>""" if fases.get(m) else ""}<p>{inline(s.entrega(x, a))}.</p><p><a href="../encontros/{x["encontro"]:02d}.html">Encontro {x["encontro"]}</a>, aula {a}.</p></div></li>'
        mod = {"modelo_relatorio": "Relatório técnico, um capítulo por checkpoint", "modelo_canvas": "Machine Learning Canvas, versões 1 a 4", "modelo_formularios": "Dados pessoais, autorização, vídeo, devolutiva e avaliação entre pares"}
        ms = "".join(f'<li><a href="{m}.docx" download>{m}.docx</a>: {t}</li>' for m, t in mod.items())
        s.pagina("projeto/index.html", "Atividade Vivencial", f"""
<section><h2>Uma decisão melhor, para alguém de verdade</h2><p>Seu grupo, de 3 a 5 pessoas, usa dados para ajudar uma organização a tomar uma decisão. O trabalho dura o semestre inteiro e vale toda a nota (AV3). A disciplina é de extensão: o resultado precisa ser devolvido a quem pode usá-lo.</p>
<p>Não é preciso usar várias técnicas. Um modelo simples, bem justificado e bem avaliado pode receber a nota máxima.</p></section>
<section><h2>Linha do tempo</h2><ol class="marcos">{marcos}</ol></section>
<section><h2>Documentos</h2><ul><li><a href="roteiro.html">Roteiro</a>, com as seis etapas e onde buscar dados</li><li><a href="checkpoints.html">Checkpoints</a>, com as listas de verificação</li><li><a href="rubrica.html">Rubrica</a>: leia antes de começar</li><li><a href="canvas.html">Machine Learning Canvas</a>, com exemplo preenchido</li></ul>
<h3>Modelos em Word</h3><ul>{ms}</ul><p>O termo de autorização de uso de dados é um modelo didático, sem revisão jurídica. Fale com o professor antes de usá-lo.</p></section>
<section class="nota"><h2>Dados de pessoas</h2><p>Nunca publique nomes, CPF, telefones ou trabalhos com dados de clientes. Retirar o nome não basta: veja o <a href="../encontros/17.html">encontro 17</a>.</p></section>
""", onde="Projeto do semestre", resumo="Um problema real do Ceará, resolvido com dados.")

    def textos(s):
        def doc(origem, caminho, titulo, resumo, corta=None, larga=False):
            t = ler(origem)
            if corta:
                assert corta in t, f"{origem}: {corta}"
                t = t[:t.index(corta)]
            t = re.sub(r"^# .+\n", "", t)
            s.pagina(caminho, titulo, f'<div class="texto">{s.texto(t, "../" * caminho.count("/"), larga)}</div>', resumo=resumo)
        doc("atividade_vivencial/roteiro_otimizado.md", "projeto/roteiro.html", "Roteiro do projeto", "O que fazer, quando entregar e como será avaliado.")
        doc("atividade_vivencial/checkpoints.md", "projeto/checkpoints.html", "Checkpoints", "Cinco paradas para conferir o rumo antes da entrega final.", corta="## 4. Ficha de comentários")
        doc("atividade_vivencial/rubrica_avaliacao.md", "projeto/rubrica.html", "Rubrica", "Os critérios, os níveis e um exemplo de cálculo.", corta="## 8. Ficha de correção", larga=True)
        doc("atividade_vivencial/machine_learning_canvas.md", "projeto/canvas.html", "Machine Learning Canvas", "O projeto inteiro em uma página.")
        doc("referencias/bibliografia.md", "referencias.html", "Referências", "Livros do plano de ensino, apoio para Python e os estudos de caso.")
        doc("docs/faq.md", "apoio/perguntas.html", "Perguntas frequentes", "Laboratórios, notebooks, dados e avaliação.")
        doc("docs/convencoes-de-calculo.md", "apoio/convencoes.html", "Convenções de cálculo", "Seu número saiu diferente do slide? O motivo pode estar aqui.")
        doc("docs/notacao.md", "apoio/notacao.html", "Notação", "Símbolos e fórmulas, com o encontro em que aparecem.")
        base = s.cfg["endereco"] or "/"
        s.grava("404.html", f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Página não encontrada</title><style>body{{margin:0;background:#132190;color:#fff;font:18px/1.6 Helvetica,Arial,sans-serif;padding:14vh 8vw}}h1{{font-size:clamp(32px,6vw,56px);line-height:1.1;margin:0 0 16px}}a{{color:#fff}}</style></head><body><main><h1>Esta página não existe</h1><p>O endereço pode ter mudado. <a href="{e(base)}">Volte ao início do portal</a> e escolha um encontro.</p></main></body></html>\n')


if __name__ == "__main__":
    saida = sys.argv[sys.argv.index("--saida") + 1] if "--saida" in sys.argv else RAIZ / "_site"
    s = Site(saida).gera()
    print(f"{saida}: {len(list(pathlib.Path(saida).rglob('*.html')))} páginas, {len(s.copias)} arquivos copiados")
    fora = [c for c, m in s.labs.items() if not m["portal"]]
    if fora:
        print("Aguardando decisão, fora do portal:", ", ".join(fora))
