# Como refazer o material

Para quem mantém o repositório. Rode tudo **na raiz**. Instalação: `pip install -r requirements-dev.txt` e `playwright install chromium`. Os slides precisam de uma distribuição LaTeX com `latexmk` e `biber`.

## O que se edita e o que é gerado

| Para mudar | Edite | Depois rode |
|---|---|---|
| Laboratório | `fontes_lab/` ou `comum/laboratorio/` | `python scripts/monta_laboratorios.py` |
| Notebook | `fontes_notebooks/` | `python scripts/monta_notebooks.py --testar` |
| Lista de exercícios | `fontes_listas/` e, para os números, `scripts/calcula_listas.py` | `python scripts/monta_listas.py` |
| Código mostrado no slide | `scripts/codigos_unidade0X.py` | `python scripts/executa_codigos.py` e compile |
| Texto do slide | `unidades/.../slides/encontroNN_*.tex` | `bash scripts/compilar.sh` com o arquivo |
| Base de dados | `scripts/gera_bases_unidade0X.py` | `python scripts/refaz_tudo.py` e `python scripts/gera_dicionario.py` |
| Portal | `site/gera_site.py`, `site/estilo.css` e `site/config.json` | `python site/gera_site.py` |
| Tabela do README | nada: é gerada | `python scripts/gera_readme.py` |
| Cronograma, matriz e `aulas.json` | a fonte está no material do professor | `python gerador/gera_docs.py` com o caminho deste repositório |

## Testes

| Comando | O que faz | Tempo |
|---|---|---|
| `pytest -m "not lento" -n auto` | O essencial, para o dia a dia | cerca de 2 minutos |
| `pytest -n auto` | Tudo, inclusive refazer o material em uma pasta limpa | cerca de 6 minutos |
| `pytest tests/notebooks -k N05` | Só um notebook | segundos |

| Pasta | O que confere |
|---|---|
| `tests/reprodutibilidade` | Saída dos códigos × saída gravada × texto do slide; pasta limpa; convenções de cálculo |
| `tests/notebooks` | Os 27 notebooks, com os valores originais e com as mudanças pedidas, contra o bloco Respostas |
| `tests/laboratorios` | Os 18 laboratórios: erros, tela de celular e números iguais aos do Python |
| `tests/listas` | Números das listas, padrões de resposta e cobertura dos encontros |
| `tests/publicacao` | Dados pessoais, arquivos proibidos, histórico, links, documentos em dia e fluxos do GitHub |
| `tests/portal` | Links, conteúdo de cada página, arquivos copiados e acessibilidade, com o axe |

**Margens.** A comparação aceita uma unidade na última casa mostrada. O Prophet tem margem de 5%, porque muda um pouco entre versões e sistemas. Ao refazer tudo em uma pasta limpa, a margem também é de 5%. O teste mostra toda diferença maior que isso.

Se um teste falhar depois de atualizar uma biblioteca, descubra o motivo antes de mudar o número esperado.

## Laboratórios e notebooks

Cada laboratório é um arquivo HTML único, que abre sem internet. **Não edite o arquivo final.** Mude o texto em `fontes_lab/` ou o estilo em `comum/laboratorio/` e rode `python scripts/monta_laboratorios.py`. Os laboratórios H01 a H05 usam bases calculadas antes por `python scripts/gera_dados_labs_unidade02.py`, os H06 a H08, por `python scripts/gera_dados_labs_unidade02b.py`, os H09 a H11, por `python scripts/gera_dados_labs_unidade03.py`, os H12 a H14, por `python scripts/gera_dados_labs_unidade03b.py`, e os H15 e H16, por `python scripts/gera_dados_labs_unidade04.py`. Os cinco gravam `fontes_lab/dados/*.json`.

Os notebooks nascem de `fontes_notebooks/*.py`. Rode `python scripts/monta_notebooks.py`; com `--testar`, cada um também é executado (requer as bibliotecas de desenvolvimento).

## Compilar

1. Confira se `libs/` tem os arquivos originais do template: `unifor_format.cls`, `preamble.tex`, `code_style.tex`, `UNIFOR_Marca_RGB-06.png` e `UNIFOR_Marca_RGB-01.pdf`.
2. Na raiz, rode: `bash scripts/compilar.sh unidades/unidade_01_crisp_dm/slides/encontro01_decisao_fundamentos.tex`
3. O PDF sai em `build/`.

**Conferir e atualizar:** `python scripts/confere_slides.py` compila os 18 encontros e acusa citação indefinida, texto sobre o rodapé ou fora da página e PDF desatualizado. Leva cerca de 8 minutos. Para um só, com troca do PDF do repositório: `python scripts/confere_slides.py 16 --gravar`.

No Overleaf, envie a pasta inteira e defina o `.tex` do encontro como documento principal. Se as imagens ou os dados não forem encontrados, crie na raiz um `main.tex` com `\input{unidades/...}`. O Overleaf não foi testado.

## Refazer os números

**Tudo de uma vez:** `python scripts/refaz_tudo.py` cria as pastas que faltarem e refaz bases, dados dos slides, laboratórios e notebooks, na ordem certa. Leva de 2 a 3 minutos. Se nada mudou, os arquivos saem idênticos. As etapas abaixo servem para refazer só uma parte.

`python scripts/gera_encontro01.py` confere os números do encontro 1 e recria os dados do gráfico. A base `datasets/clientes_rfv.csv` é sintética.

Unidade II, nesta ordem (requer numpy, pandas, scikit-learn, scipy, statsmodels e prophet):

1. `python scripts/gera_bases_unidade02.py` cria as bases sintéticas em `datasets/`: lojas, vendas mensais, crediário e cancelamento.
2. `python scripts/executa_codigos.py` roda os códigos de `scripts/codigos_unidade02.py` e grava em `slides/dados` o código e a saída que os slides mostram.
3. `python scripts/gera_graficos_unidade02.py` grava os dados dos gráficos e imprime os números de apoio.

Unidade III, nesta ordem (requer também mlxtend):

1. `python scripts/gera_aula18.py` recria `clientes_rfv.csv` e os gráficos do K-Means (encontro 9).
2. `python scripts/gera_bases_unidade03.py` cria as bases sintéticas: perfil das lojas, entregas, municípios fictícios, vendas diárias, compras no cartão e cestas.
3. `python scripts/executa_codigos.py e9 e10 e11 e12 e13` roda os códigos de `scripts/codigos_unidade03.py`.
4. `python scripts/gera_graficos_unidade03.py` grava os dados dos gráficos e imprime os números de apoio.

Unidade IV, nesta ordem (requer também matplotlib, openpyxl e joblib, e usa `cancelamento.csv` e `vendas_mensais.csv` da Unidade II):

1. `python scripts/gera_bases_unidade04.py` cria as bases sintéticas: previsto e realizado, estoque, clube em uso, clientes do mês, crédito por região e pesquisa sem nome.
2. `python scripts/executa_codigos.py e14 e15 e16 e17` roda os códigos de `scripts/codigos_unidade04.py`.
3. `python scripts/gera_graficos_unidade04.py` grava os dados dos gráficos e imprime os números de apoio.

O encontro 18 não tem código.

Sem argumentos, `executa_codigos.py` roda as Unidades II, III e IV.

Os números escritos no texto dos slides não se atualizam sozinhos. Se mudar uma base, confira-os.

## Conferir os laboratórios

`python scripts/confere_laboratorios.py` abre os laboratórios H01 a H16, mexe nos controles e compara 443 valores da tela com a mesma conta refeita em Python. Para conferir só alguns, informe os códigos: `python scripts/confere_laboratorios.py H06 H13`. Requer playwright, com `playwright install chromium`. O resultado da revisão geral está em `planejamento/revisao_fase6.md`.
