# Como contribuir

Obrigado pelo interesse. Correções pequenas, como erro de digitação ou de conta, são muito bem-vindas.

## Antes de começar

1. Abra uma *issue* e diga o que encontrou, com o encontro, o laboratório ou o notebook.
2. Para mudanças grandes, espere a resposta antes de produzir.
3. **Nunca inclua** nomes, notas ou trabalhos de alunos, dados de empresas parceiras, chaves de acesso ou PDFs de livros e artigos.

## Regras de conteúdo

- Português simples, para alunos de Gestão que nunca programaram.
- A aula começa por uma **decisão de negócio**, e não pela técnica.
- Toda conta traz um exemplo com números e uma frase de interpretação.
- Slide, laboratório e notebook usam o mesmo problema, os mesmos dados e a mesma [notação](docs/notacao.md).
- Números vêm de código executado. Nunca escreva um resultado de memória.
- Compare sempre com uma referência simples e declare os limites da conclusão.
- Diga que os dados são sintéticos.

## Regras de código

- Semente fixa em todo sorteio.
- Nenhum caminho absoluto: tudo roda a partir da raiz.
- Transformações aprendidas só no treino.
- Série temporal sem embaralhar.
- Gráfico de barras com eixo no zero. A cor nunca é a única pista.
- `ruff check .` sem avisos. Não reescreva um script que funciona só por estilo.

## Não edite arquivos gerados

Os laboratórios e notebooks de `unidades/` e as listas de `listas/` são montados por scripts. A tabela do que editar está em [como refazer o material](docs/como-refazer.md).

## Nova base de dados

1. Crie-a em um script `scripts/gera_bases_*.py`, com semente fixa.
2. Descreva cada coluna em `scripts/gera_dicionario.py` e rode-o. O script para com erro se faltar uma descrição.
3. Ao contribuir, você concorda em publicar o código sob MIT e o conteúdo sob CC BY-NC-SA 4.0.
4. Se o dado não for sintético, informe fonte, data, licença e se há dado pessoal.

## Nova questão de lista

1. Escreva-a em `fontes_listas/`, no estilo discursivo do ENADE: situação, dados, itens com verbo de comando e valor, e padrão de resposta. Os valores dos itens somam 10.
2. Calcule os números em `scripts/calcula_listas.py` e cite cada um pelo nome, como `{{prev:2}}`.
3. Rode `python scripts/monta_listas.py`.

## Antes de enviar

```bash
python scripts/refaz_tudo.py
python scripts/gera_dicionario.py
python scripts/gera_readme.py
python site/gera_site.py
ruff check .
pytest -n auto
```

Se mudou um slide, rode `python scripts/confere_slides.py NN --gravar`, com o número do encontro, e olhe as páginas.

Ao abrir um *pull request*, o GitHub repete todas as conferências.

## Novo laboratório

1. Escreva o texto em `fontes_lab/uN__hNN_nome.html`, a partir de um laboratório existente. O estilo e as funções vêm de `comum/laboratorio/`.
2. Se precisar de dados prontos, grave-os com um `scripts/gera_dados_labs_*.py` e inclua o script em `refaz_tudo.py`.
3. Escreva uma função em `scripts/confere_laboratorios.py` que refaça as contas em Python.
4. Monte com `python scripts/monta_laboratorios.py`.

## Novo notebook

1. Escreva `fontes_notebooks/uN__NNN_nome.py`, com os três níveis e o bloco Respostas.
2. Monte e execute com `python scripts/monta_notebooks.py --testar`.
3. Inclua os números das respostas em `tests/notebooks/test_respostas.py`.

## Novo encontro ou troca de aula

1. Copie um `.tex` da mesma unidade e mantenha o nome `encontroNN_tema.tex`.
2. Confira e grave o PDF com `python scripts/confere_slides.py NN --gravar`.

**Para todos:** o vínculo entre aula, laboratório e notebook fica em `planejamento/aulas.json`, que é gerado pelo professor. Depois da mudança, rode `gera_readme.py`, `site/gera_site.py` e os testes.
