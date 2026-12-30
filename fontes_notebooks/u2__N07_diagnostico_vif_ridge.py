# %% [markdown]
# # N07 – Diagnóstico, VIF e Ridge
# **Análise Preditiva de Negócios · Aula 7 · em duplas**
#
# **Pergunta de negócio:** o modelo das lojas tem R² alto. Dá para confiar nos coeficientes?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `lojas.csv` (a base já limpa).
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Os coeficientes fazem sentido?

# %%
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

arquivo = "lojas.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

base = pd.read_csv(arquivo)
base["shopping"] = (base["tipo_ponto"] == "shopping").astype(int)

def vif(x):                                          # quanto cada variável repete as outras
    saida = {}
    for alvo in x:
        outras = [c for c in x if c != alvo]
        saida[alvo] = 1 / (1 - LinearRegression().fit(base[outras], base[alvo]).score(base[outras], base[alvo]))
    return pd.Series(saida)

def resumo(x):
    m = LinearRegression().fit(base[x], base["faturamento_mil"])
    print("R2:", round(m.score(base[x], base["faturamento_mil"]), 3))
    return pd.DataFrame({"coeficiente": pd.Series(m.coef_, x).round(3), "VIF": vif(x).round(1)})

todas = ["area_m2", "vagas", "fluxo_dia", "divulgacao_mil", "shopping"]
resumo(todas)

# %% [markdown]
# **Repare nas vagas:** o coeficiente é negativo. Lido ao pé da letra, cada vaga a mais reduziria o faturamento em R$ 1,94 mil. Área e vagas têm VIF perto de 28: contam a mesma história.
#
# ## Nível 2 – Modificar
# ### 2. Retire uma variável e refaça

# %%
menos = ["area_m2", "fluxo_dia", "divulgacao_mil", "shopping"]   # Altere aqui: teste também sem a área
resumo(menos)

# %% [markdown]
# **Responda:** o R² caiu muito? Os coeficientes ficaram mais fáceis de explicar?
#
# ### 3. Procure formas nos resíduos
# O que se espera é uma nuvem sem forma, em volta do zero.

# %%
modelo = LinearRegression().fit(base[menos], base["faturamento_mil"])
previsto = modelo.predict(base[menos])
residuo = base["faturamento_mil"] - previsto
plt.scatter(previsto, residuo, alpha=0.6); plt.axhline(0, color="red")
plt.xlabel("Previsto (R$ mil)"); plt.ylabel("Resíduo (R$ mil)"); plt.title("Há curva, funil ou grupo?"); plt.show()

# %% [markdown]
# ### 4. Um defeito de propósito
# A célula cria um alvo em que o erro cresce com a loja. Compare com o gráfico anterior.

# %%
import numpy as np
sorteio = np.random.default_rng(1)
forca = 0.15                                         # Altere aqui: teste 0.05 e 0.30
alvo = previsto * (1 + forca * sorteio.normal(size=len(base)))
m = LinearRegression().fit(base[menos], alvo)
plt.scatter(m.predict(base[menos]), alvo - m.predict(base[menos]), alpha=0.6, color="darkorange"); plt.axhline(0, color="red")
plt.xlabel("Previsto (R$ mil)"); plt.ylabel("Resíduo (R$ mil)"); plt.title("Funil: o erro cresce com a loja"); plt.show()

# %% [markdown]
# ## Nível 3 – Desafio
# ### 5. Ridge: ficar com as duas e conter os coeficientes
# Aqui as variáveis são padronizadas. Por isso, os coeficientes têm outra escala. A partir de que força (`alpha`) o sinal das vagas deixa de ser negativo?

# %%
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
Z = StandardScaler().fit_transform(base[todas])
forcas = [0.1, 1, 3, 5, 10, 100, 1000]               # Altere aqui
pd.DataFrame({a: Ridge(alpha=a).fit(Z, base["faturamento_mil"]).coef_ for a in forcas}, index=todas).round(1)

# %% [markdown]
# ### 6. A equação do artigo, posta à prova
# A equação publicada usou os valores t no lugar dos coeficientes. Teste com um imóvel que você conhece.

# %%
from math import log10
vagas, valor_m2, vendidas = 2, 6000, 30              # Altere aqui (segmento médio)
certo  = 3.36 + 0.58 * log10(vagas + 1) + 0.67 * log10(valor_m2 + 1) - 0.06 * log10(vendidas + 1) - 0.35
errado = 12.19 + 8.895 * log10(vagas + 1) + 9.66 * log10(valor_m2 + 1) - 4.751 * log10(vendidas + 1) - 12.409
print(f"Com os coeficientes da tabela: R$ {10 ** certo - 1:,.0f}")
print(f"Com a equação publicada: 1 seguido de {errado:.0f} zeros, em reais")

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 2:** o R² vai de 0,873 para 0,870. Quase nada se perde, e os VIF ficam abaixo de 5.
# - **Item 3:** nuvem sem forma. **Item 4:** funil. Correção: usar o logaritmo ou informar o erro em porcentagem.
# - **Item 5:** entre 3 e 5. Com força de 3, o coeficiente das vagas é −0,3; com 5, já é 3,1. Com 1.000, tudo encolhe, até o que importa.
# - **Item 6:** com a tabela, R$ 535 mil; com a equação publicada, um número com mais de 30 zeros. Um minuto de conta revela o engano.
#
# </details>

# %% [markdown]
# ## Para o projeto (CP2)
# 1. Calcule o VIF ou a correlação entre as variáveis do grupo. Alguma dupla conta a mesma história?
# 2. Alguma variável foi calculada **a partir do alvo**? Se foi, retire: é vazamento.
#
# *Parte 6: coeficientes da tabela 5 de Nunes, Barros Neto e Freitas (2019), Ambiente Construído, v. 19, n. 1.*
