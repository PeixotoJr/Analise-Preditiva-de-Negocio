# %% [markdown]
# # N28 – Do modelo à decisão: valor esperado
# **Análise Preditiva de Negócios · Aula 28 · em duplas**
#
# **Pergunta de negócio:** a quem oferecer o benefício do clube, e quanto isso rende em reais?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivo: `cancelamento.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Vale a pena oferecer a este cliente?
# A oferta custa R$ 20, convence 30% de quem ia cancelar, e cada cliente mantido vale R$ 300.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

arquivo = "cancelamento.csv"
if not os.path.exists(arquivo):          # no Colab, pede o arquivo da base
    from google.colab import files
    files.upload()

custo, eficacia, valor = 20, 0.30, 300
clientes = pd.DataFrame({"chance": [0.08, 0.30, 0.60]}, index=["Davi", "Elisa", "Fábio"])      # Altere aqui, se quiser
clientes["valor da oferta (R$)"] = clientes["chance"] * eficacia * valor - custo
clientes["oferecer?"] = np.where(clientes["valor da oferta (R$)"] > 0, "sim", "não")
print("Compensa a partir de:", round(custo / (eficacia * valor), 3))
clientes.round(2)

# %% [markdown]
# ### 2. Quatro estratégias, em reais
# O modelo é a regressão logística da aula 11. O resultado é medido no teste, com 900 clientes.

# %%
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

clube = pd.read_csv(arquivo)
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
Xtr, Xte, ytr, yte = train_test_split(clube[x], clube["cancelou"], test_size=0.3, stratify=clube["cancelou"], random_state=42)
logistica = make_pipeline(StandardScaler(), LogisticRegression()).fit(Xtr, ytr)
prob = logistica.predict_proba(Xte)[:, 1]
y = yte.values

def resultado(oferecer, custo, eficacia, valor):     # ganho esperado menos custo
    return eficacia * valor * y[oferecer].sum() - custo * oferecer.sum()

def comparar(custo, eficacia, valor):
    limiar = custo / (eficacia * valor)
    opcoes = {"Ninguém": prob > 1, "Todos": prob >= 0, "Regra atual (mais de 30 dias)": Xte["dias_sem_comprar"].values > 30,
              f"Modelo, limiar {limiar:.2f}": prob >= limiar}
    return pd.DataFrame({n: {"ofertas": o.sum(), "iam cancelar": y[o].sum(), "resultado (R$)": round(resultado(o, custo, eficacia, valor))}
                         for n, o in opcoes.items()}).T

comparar(20, 0.30, 300)

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. E se o cliente valer mais?
# Antes de executar, **escreva o seu palpite**: com o cliente a R$ 500, o limiar sobe ou desce? O modelo passa a oferecer a mais ou a menos gente?

# %%
valor = 500                                          # Altere aqui: 300, 500 ou outro
custo = 20                                           # Altere aqui, se quiser
eficacia = 0.30                                      # Altere aqui, se quiser

comparar(custo, eficacia, valor)

# %% [markdown]
# ### 4. A curva do resultado: logística e floresta
# A floresta é a da aula 13. Volte o `valor` para 300 no item 3, execute-o de novo e depois execute esta célula.

# %%
from sklearn.ensemble import RandomForestClassifier
floresta = RandomForestClassifier(n_estimators=300, min_samples_leaf=10, random_state=42).fit(Xtr, ytr)
chances = {"Logística": prob, "Floresta": floresta.predict_proba(Xte)[:, 1]}
conta = custo / (eficacia * valor)
limiares = np.sort(np.append(np.arange(0.05, 0.71, 0.01), conta))
for nome, p in chances.items():
    curva = [resultado(p >= l, custo, eficacia, valor) for l in limiares]
    plt.plot(limiares, curva, linewidth=3, label=nome)
    print(f"{nome:10s} no limiar da conta ({conta:.2f}): R$ {resultado(p >= conta, custo, eficacia, valor):5.0f} | no pico ({limiares[np.argmax(curva)]:.2f}): R$ {max(curva):5.0f}")
plt.axhline(0, color="gray"); plt.axvline(conta, color="darkorange", linestyle="--")
plt.xlabel("Limiar"); plt.ylabel("Resultado no teste (R$)"); plt.legend(); plt.show()

# %% [markdown]
# **A diferença entre os dois é de verdade?** Sorteamos o teste de novo, 1.000 vezes, com repetição. Se a faixa passa pelo zero, os dados não separam os modelos.

# %%
sorteio = np.random.default_rng(1)
def lucro(p): return np.where(p >= conta, eficacia * valor * y - custo, 0)              # um valor por cliente
diferenca = lucro(chances["Floresta"]) - lucro(chances["Logística"])
repeticoes = [sorteio.choice(diferenca, len(diferenca)).sum() for _ in range(1000)]
baixo, alto = np.percentile(repeticoes, [2.5, 97.5])
print(f"Floresta menos logística: R$ {diferenca.sum():.0f} | faixa de 95%: de R$ {baixo:.0f} a R$ {alto:.0f}")

# %% [markdown]
# ### 5. O projeto se paga?
# As mesmas 100 ofertas a cada 900 clientes, em um clube de 3.000. Só a eficácia muda.

# %%
para_comecar = 12000                                 # Altere aqui, se quiser
para_manter = 500                                    # Altere aqui, se quiser (por mês)
cenarios = {"Pessimista": 0.20, "Provável": 0.30, "Otimista": 0.40}                     # Altere aqui: a eficácia de cada cenário

ofertas = prob >= 20 / (0.30 * 300)
tabela = pd.DataFrame({n: {"eficácia": e, "por mês (R$)": round(resultado(ofertas, 20, e, 300) * 3000 / 900 - para_manter, -1)} for n, e in cenarios.items()}).T
tabela["saldo no 1º ano (R$)"] = 12 * tabela["por mês (R$)"] - para_comecar
tabela["meses para se pagar"] = np.where(tabela["por mês (R$)"] > 0, (para_comecar / tabela["por mês (R$)"]).round(1), np.inf)
print(f"A oferta empata com eficácia de {20 * ofertas.sum() / (300 * y[ofertas].sum()):.0%}, antes do custo mensal")
tabela

# %% [markdown]
# **Frase da entrega:**
#
# > Com limiar ____, esperamos R$ ____ por mês, contra R$ ____ da prática atual. A conclusão depende de ____.
#
# *Para passar do teste ao mês, multiplique por 3.000 ÷ 900.*
#
# ## Nível 3 – Desafio
# ### 6. O piloto consegue descobrir a eficácia?
# Simulamos um sorteio: metade recebe a oferta, metade não. A eficácia verdadeira é de 30%, mas o gestor só vê o resultado do piloto. Quantos clientes são necessários para confiar nele?

# %%
clientes_no_piloto = 400                             # Altere aqui: 100, 400, 2000 ou 10000
taxa_sem_oferta = 0.34                               # um em cada três clientes de risco alto cancela

metade = clientes_no_piloto // 2
sorteio = np.random.default_rng(2)
sem_oferta = sorteio.binomial(metade, taxa_sem_oferta, 5000)                             # 5.000 pilotos imaginários
com_oferta = sorteio.binomial(metade, taxa_sem_oferta * (1 - 0.30), 5000)
estimada = 1 - com_oferta / np.maximum(sem_oferta, 1)
plt.hist(estimada, bins=np.arange(-1, 1.01, 0.05)); plt.axvline(0.30, color="darkorange", linewidth=3); plt.axvline(0.20, color="red", linestyle="--")
plt.xlabel("Eficácia que o piloto mostraria (laranja: a verdadeira; vermelho: o empate)"); plt.ylabel("Pilotos"); plt.show()
print(f"95% dos pilotos mostrariam entre {np.percentile(estimada, 2.5):.0%} e {np.percentile(estimada, 97.5):.0%}")
print(f"Pilotos que mandariam parar, por mostrar menos de 20%: {(estimada < 0.20).mean():.0%}")

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 2:** oferecer a todos perde R$ 10.260. A regra atual também perde: R$ 480. O modelo faz 100 ofertas e rende R$ 1.060.
# - **Item 3:** o limiar **desce** de 0,22 para 0,13. Se cada cliente mantido vale mais, compensa arriscar com chances menores. São 185 ofertas, com resultado de R$ 3.350. A regra atual passa a dar lucro (R$ 1.920), mas o modelo ainda ganha.
# - **Item 4:** com R$ 300, a logística rende R$ 1.060, e a floresta, R$ 1.050: empate. Com R$ 500, a floresta parece ganhar por R$ 680, mas a faixa vai de −R$ 391 a R$ 1.800 e passa pelo zero. No empate, fique com o modelo mais fácil de explicar. E não use o limiar do pico: ele foi achado no próprio teste.
# - **Item 5:** no cenário provável, o projeto se paga em 4 meses. Com eficácia de 20%, perde R$ 370 por mês e nunca se paga (`inf`). A conclusão depende da eficácia, que é um palpite.
# - **Frase da entrega:** com limiar 0,22, esperamos cerca de R$ 3.530 por mês, contra −R$ 1.600 da prática atual, sem contar os R$ 500 de manutenção. A conclusão depende de a oferta convencer mais de 20%.
# - **Item 6:** com 400 clientes, 95% dos pilotos mostrariam entre 3% e 49%, e um em cada cinco mandaria parar uma oferta que funciona. Com 2.000, a faixa vai de 19% a 39%, e o engano cai para 4%. Com 100, o piloto quase não informa: pode até mostrar eficácia negativa. Piloto pequeno serve para testar a **execução**; para medir a eficácia, é preciso mais gente ou mais meses.
#
# </details>

# %% [markdown]
# ## Para o projeto (CP5)
# 1. Escrevam a conta de vocês: custo da ação, eficácia e valor. Marquem qual dos três é **palpite**.
# 2. Comparem o modelo com **ninguém, todos e a regra atual**. Sem essa comparação, não dá para dizer que ele ajuda.
