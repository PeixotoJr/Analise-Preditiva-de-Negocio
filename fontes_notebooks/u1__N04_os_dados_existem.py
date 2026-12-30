# %% [markdown]
# # N04 – Os dados existem mesmo?
# **Análise Preditiva de Negócios · Aula 4 · apoio ao CP1 · em casa, cerca de 20 minutos**
#
# **Pergunta:** a base que o grupo encontrou serve para responder à pergunta do projeto?
#
# O CP1 pede uma fonte de dados **aberta e conferida**, e não apenas citada. Este notebook faz a conferência e escreve uma ficha para o Capítulo 1 do relatório. Ele **não corrige nada**: limpar é assunto da aula 5.
#
# 1. Execute tudo uma vez com a base de exemplo (`lojas_bruta.csv`, da empresa fictícia Rede Aroeira).
# 2. Depois, troque os pontos marcados com **Altere aqui** e execute de novo com a base do grupo.
#
# > **Atenção:** não envie para cá nomes, CPF, telefones ou outros dados pessoais. Se a base tiver, retire as colunas **antes**, no computador de quem tem autorização.

# %% [markdown]
# ## 1. Abrir

# %%
arquivo   = "lojas_bruta.csv"            # Altere aqui: nome do arquivo (.csv ou .xlsx)
separador = ","                          # Altere aqui: muitos arquivos brasileiros usam ";"
decimal   = "."                          # Altere aqui: use "," se os números forem como 1885,80

import os
import pandas as pd

if not os.path.exists(arquivo):
    from google.colab import files
    files.upload()

if arquivo.endswith(".xlsx"):
    base = pd.read_excel(arquivo)
else:
    try:
        base = pd.read_csv(arquivo, sep=separador, decimal=decimal)
    except UnicodeDecodeError:           # acentos gravados em outro padrão, comum em arquivos antigos
        base = pd.read_csv(arquivo, sep=separador, decimal=decimal, encoding="latin-1")

print(f"{base.shape[0]} linhas e {base.shape[1]} colunas")
if base.shape[1] == 1:
    print("Só uma coluna? O separador deve estar errado. Tente trocar a vírgula por ponto e vírgula.")
base.head()

# %% [markdown]
# ## 2. O que há em cada coluna
# Procure por três sinais: número que virou **texto**, coluna quase **vazia** e coluna com **um valor só**.

# %%
def tipo(coluna):
    if pd.api.types.is_bool_dtype(coluna): return "sim ou não"
    if pd.api.types.is_numeric_dtype(coluna): return "número"
    if pd.api.types.is_datetime64_any_dtype(coluna): return "data"
    return "texto"

resumo = pd.DataFrame({
    "tipo": [tipo(base[c]) for c in base],
    "ausentes": [base[c].isna().sum() for c in base],
    "valores_diferentes": [base[c].nunique() for c in base],
    "exemplos": [", ".join(base[c].dropna().astype(str).unique()[:4]) for c in base]}, index=base.columns)
resumo

# %% [markdown]
# ## 3. Uma linha é o quê?
# Diga que coluna, ou conjunto de colunas, deveria identificar **uma linha**. Exemplos: `["loja"]`, `["cliente", "mes"]`.

# %%
chave = ["loja"]                         # Altere aqui
unidade = "uma loja"                     # Altere aqui: complete "cada linha é..."

repetidas = base.duplicated(subset=chave, keep=False)
iguais = base.duplicated().sum()
print(f"Cada linha é {unidade}? {base[chave].drop_duplicates().shape[0]} combinações em {len(base)} linhas.")
print(f"Linhas totalmente repetidas: {iguais}")
base[repetidas].sort_values(chave).head(6)

# %% [markdown]
# **Leitura.** Se há mais linhas que combinações, ou existem repetições por engano, ou a unidade de análise **não é** a que você pensou. As duas coisas precisam ser explicadas.

# %% [markdown]
# ## 4. O alvo está lá?
# Se o projeto é de agrupamento, associação ou outro **sem alvo**, escreva `alvo = None`.

# %%
alvo = "faturamento_mil"                 # Altere aqui

if alvo is None:
    texto_alvo = "não se aplica (projeto sem alvo)"
elif alvo not in base.columns:
    texto_alvo = f"NÃO ENCONTRADO: {alvo}"
else:
    y = base[alvo]
    texto_alvo = f"{alvo}, com {y.isna().sum()} valores ausentes"
    print(y.describe().round(1) if tipo(y) == "número" and y.nunique() > 10 else y.value_counts(dropna=False))
print("\nAlvo:", texto_alvo)

# %% [markdown]
# **Olhe o mínimo e o máximo.** Eles são possíveis? Na base de exemplo, o maior faturamento é 1.812 mil reais, e três em cada quatro lojas ficam abaixo de 233. Erro de digitação ou uma loja especial? Só o parceiro sabe dizer.

# %% [markdown]
# ## 5. Há sinal de dado pessoal?
# A busca olha só o **nome** das colunas. Ela ajuda, mas não substitui a leitura do grupo.

# %%
import re
sinais = r"nome|cpf|rg$|telefone|celular|e.?mail|endere|cep|nascimento|placa|matricula|raca|cor$|religi|saude|doenca|biometr"
sem_acento = lambda t: t.lower().translate(str.maketrans("áàâãéêíóôõúç", "aaaaeeiooouc"))
suspeitas = [c for c in base.columns if re.search(sinais, sem_acento(str(c)))]
print("Colunas para conversar com o professor:", suspeitas if suspeitas else "nenhuma pelo nome")

# %% [markdown]
# ## 6. Ficha para o Capítulo 1
# Preencha, execute e copie o resultado para o `modelo_relatorio.docx`.

# %%
fonte     = "(órgão ou empresa, com o link)"             # Altere aqui
acesso    = "(data em que o grupo baixou)"               # Altere aqui
periodo   = "(de quando a quando vão os dados)"          # Altere aqui
permissao = "(dado público, licença ou autorização)"     # Altere aqui
plano_b   = "(outra base, se esta não servir)"           # Altere aqui

com_falta = resumo[resumo["ausentes"] > 0]["ausentes"]
print(f"""FICHA DA BASE
Arquivo: {arquivo} ({base.shape[0]} linhas e {base.shape[1]} colunas)
Fonte: {fonte}
Acesso: {acesso}
Período: {periodo}
Permissão de uso: {permissao}
Unidade de análise: cada linha é {unidade}
Alvo: {texto_alvo}
Linhas totalmente repetidas: {iguais}
Colunas com valores ausentes: {', '.join(f'{c} ({n})' for c, n in com_falta.items()) or 'nenhuma'}
Possíveis dados pessoais: {', '.join(suspeitas) or 'nenhum pelo nome das colunas'}
Plano B: {plano_b}""")

# %% [markdown]
# ## 7. A base serve?
# Responda em grupo. Um "não" agora é barato; na aula 15, é caro.
#
# - [ ] O arquivo abriu e tem o que a fonte prometia.
# - [ ] Cada linha é a unidade de análise da nossa pergunta.
# - [ ] O alvo está na base, ou o projeto não precisa de alvo.
# - [ ] Há casos suficientes e o período é recente.
# - [ ] Podemos usar **e divulgar** os resultados.
# - [ ] As variáveis já são conhecidas **no dia da decisão**.
#
# <details><summary><b>O que a base de exemplo mostra</b></summary>
#
# - São 123 linhas para 120 lojas: três linhas entraram duas vezes.
# - `fluxo_dia` tem 9 valores ausentes.
# - `tipo_ponto` tem 4 valores diferentes, mas deveriam ser 2: `Shopping ` e `RUA` são o mesmo que `shopping` e `rua`.
# - Um faturamento está cerca de dez vezes acima do esperado.
# - A base **serve**, com problemas conhecidos. Eles serão tratados na aula 5, com registro de cada decisão.
#
# </details>
