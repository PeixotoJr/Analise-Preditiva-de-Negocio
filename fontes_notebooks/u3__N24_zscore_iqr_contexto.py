# %% [markdown]
# # N24 – Anomalias: Z-score, IQR e contexto
# **Análise Preditiva de Negócios · Aula 24 · em duplas**
#
# **Pergunta de negócio:** que dias de venda da loja merecem uma ligação para a gerente?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `vendas_diarias.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. O 40 que se esconde
# Reclamações por semana.

# %%
import numpy as np
x = np.array([10, 12, 11, 13, 12, 40])               # Altere aqui: troque o 40 e acrescente semanas

z = (x - x.mean()) / x.std(ddof=1)
q1, q3 = np.percentile(x, [25, 75])
mediana = np.median(x); mad = np.median(np.abs(x - mediana))
print("Z do último valor:       ", z[-1].round(2), "(alarme acima de 3)")
print("Limites do IQR:          ", q1 - 1.5 * (q3 - q1), "a", q3 + 1.5 * (q3 - q1))
print("Z robusto do último valor:", (0.6745 * (x[-1] - mediana) / mad).round(1), "(alarme acima de 5)")

# %% [markdown]
# ### 2. Um ano de vendas da loja

# %%
import os
import pandas as pd
import matplotlib.pyplot as plt

arquivo = "vendas_diarias.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

v = pd.read_csv(arquivo, parse_dates=["data"]).set_index("data")["vendas_mil"]
nomes = "seg ter qua qui sex sáb dom".split()
v.plot(figsize=(9, 3)); plt.ylabel("Vendas (R$ mil)"); plt.show()

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. Três regras para os mesmos dias
# Execute com os limites dados. Depois troque `limite_contexto` de 5 para **3,5**. Quantos dias a mais aparecem?

# %%
limite_z = 3                                         # Altere aqui, se quiser
fator_iqr = 1.5                                      # Altere aqui, se quiser
limite_contexto = 5                                  # Altere aqui: agora 3.5

def apontar(v):
    d = pd.DataFrame({"vendas": v, "dia": [nomes[i] for i in v.index.dayofweek]})
    q1, q3 = v.quantile([.25, .75])
    d["normal no dia"] = v.groupby(v.index.dayofweek).transform("median")          # compara cada dia com os iguais a ele
    mad = (v - d["normal no dia"]).abs().groupby(v.index.dayofweek).transform("median")
    d["Z-score"] = ((v - v.mean()) / v.std()).abs() > limite_z
    d["IQR"] = (v < q1 - fator_iqr * (q3 - q1)) | (v > q3 + fator_iqr * (q3 - q1))
    d["contexto"] = (0.6745 * (v - d["normal no dia"]) / mad).abs() > limite_contexto
    return d

d = apontar(v)
print(d[["Z-score", "IQR", "contexto"]].sum().to_string())
d[d[["Z-score", "IQR", "contexto"]].any(axis=1)]

# %% [markdown]
# ### 4. Decidir o destino de cada dia
# A gerente anotou: 17/03, uma escola comprou material para o ano; 09/05, sistema fora do ar, com venda em nota manual; 20/06, chuva forte; 04/08, “não lembro de nada diferente”; 14/10, “não sei explicar”; 28/11, Black Friday.

# %%
# Altere aqui: "manter", "corrigir" ou "investigar", e o motivo
decisoes = {"2026-03-17": ("?", "motivo"),
            "2026-05-09": ("?", "motivo"),
            "2026-06-20": ("?", "motivo"),
            "2026-08-04": ("?", "motivo"),
            "2026-10-14": ("?", "motivo"),
            "2026-11-28": ("?", "motivo")}

lista = pd.DataFrame(decisoes, index=["decisão", "motivo"]).T
lista.index = pd.to_datetime(lista.index)
d.loc[lista.index, ["dia", "vendas", "normal no dia"]].join(lista)

# %% [markdown]
# ## Nível 3 – Desafio
# ### 5. O efeito de um único zero a mais
# O extrato confirmou: em 04/08, a venda foi de R$ 20,5 mil. O que muda quando se corrige **um** dia?

# %%
corrigida = v.copy()
corrigida["2026-08-04"] = 20.5                       # Altere aqui, se quiser testar outro valor

for nome, serie in {"Antes": v, "Depois": corrigida}.items():
    r = apontar(serie)
    print(f"{nome:7s} média={serie.mean():.1f}  desvio={serie.std():.1f}  Z-score={r['Z-score'].sum()}  IQR={r['IQR'].sum()}  contexto={r['contexto'].sum()}",
          "|", [f"{i:%d/%m}" for i in r.index[r["Z-score"]]])

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 1:** o z é 2,03, abaixo de 3. O 40 puxou a média e o desvio e se escondeu. O IQR e o Z robusto o encontram.
# - **Item 3:** com limite 5, o contexto aponta os seis dias; o Z-score acha 2, e o IQR, 3. Com 3,5, aparece **um** dia a mais: 12/11, uma quinta de R$ 27,1 mil contra R$ 22,7 mil. Parece só um dia bom.
# - **Item 4, uma resposta possível:** 17/03, 20/06 e 28/11: manter, porque têm explicação. 09/05: corrigir, somando as notas manuais. 14/10: investigar os comprovantes, sem acusar ninguém. 04/08: investigar; se o extrato confirmar um zero a mais, corrigir.
# - **Item 5:** a média quase não muda (27,2 para 26,7), mas o desvio cai de 12,6 para 8,5. E o Z-score passa a apontar o **09/05**, que antes estava escondido. Um valor extremo mascarava outro. Por isso, corrija e rode de novo.
#
# </details>

# %% [markdown]
# ## Para o projeto
# 1. Listem os valores atípicos das variáveis principais. Para cada um: manter, corrigir ou investigar.
# 2. Rodem o modelo com e sem esses casos. Se a conclusão mudar, isso precisa estar no relatório.
