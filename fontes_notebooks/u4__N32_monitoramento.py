# %% [markdown]
# # N32 – Vigiar e atualizar um modelo
# **Análise Preditiva de Negócios · Aula 32 · em duplas**
#
# **Pergunta de negócio:** o modelo do clube, em uso há um ano, ainda merece confiança?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivos: `cancelamento.csv` e `clube_em_uso.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. O PSI de uma tabela pequena
# É o exemplo do slide: a fração dos clientes em cada faixa, antes e agora.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

for arquivo in ["cancelamento.csv", "clube_em_uso.csv"]:
    if not os.path.exists(arquivo):      # no Colab, pede os arquivos da base
        from google.colab import files
        files.upload()

antes = np.array([0.50, 0.30, 0.20])
agora = np.array([0.40, 0.30, 0.30])                 # Altere aqui: as três frações devem somar 1
parcelas = (agora - antes) * np.log(agora / antes)
print("Parcelas:", parcelas.round(3), "| PSI =", parcelas.sum().round(3))
print("Até 0,10: estável. De 0,10 a 0,25: atenção. Acima de 0,25: mudou muito.")

# %% [markdown]
# ### 2. Um ano de uso, mês a mês
# A AUC mede os **acertos** e só pode ser calculada depois, quando se sabe quem cancelou. O PSI olha as **entradas** e sai na hora.

# %%
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

clube, uso = pd.read_csv("cancelamento.csv"), pd.read_csv("clube_em_uso.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
def treinar(d): return make_pipeline(StandardScaler(), LogisticRegression()).fit(d[x], d["cancelou"])
def auc(m, d): return roc_auc_score(d["cancelou"], m.predict_proba(d[x])[:, 1])
modelo = treinar(clube)

def psi(antes, agora):                               # compara as fatias do treino com as de hoje
    cortes = np.unique(np.quantile(antes, [0.2, 0.4, 0.6, 0.8]))
    a, b = (np.bincount(np.searchsorted(cortes, v), minlength=len(cortes) + 1) / len(v) for v in (antes, agora))
    a, b = a.clip(0.0001), b.clip(0.0001)            # evita dividir por zero quando uma fatia fica vazia
    return ((b - a) * np.log(b / a)).sum()

painel = pd.DataFrame({mes: {"AUC": auc(modelo, d), "PSI dos dias sem comprar": psi(clube["dias_sem_comprar"], d["dias_sem_comprar"]),
                             "cancelaram (%)": 100 * d["cancelou"].mean()} for mes, d in uso.groupby("mes")}).T
fig, (e1, e2) = plt.subplots(1, 2, figsize=(10, 3.4))
e1.plot(painel.index, painel["AUC"], marker="o", linewidth=3); e1.axhline(0.72, color="red", linestyle="--"); e1.set_title("AUC (linha: 0,72)"); e1.set_xlabel("Mês de uso")
e2.bar(painel.index, painel["PSI dos dias sem comprar"]); e2.axhline(0.10, color="darkorange", linestyle="--"); e2.axhline(0.25, color="red", linestyle="--"); e2.set_title("PSI (linhas: 0,10 e 0,25)"); e2.set_xlabel("Mês de uso")
plt.tight_layout(); plt.show()
painel.round(2)

# %% [markdown]
# ## Nível 2 – Modificar
# ### 3. Outra variável também dá alerta?

# %%
variavel = "compras_mes"                             # Altere aqui: qualquer nome da lista x

print(pd.Series({mes: psi(clube[variavel], d[variavel]) for mes, d in uso.groupby("mes")}).round(2).to_string())

# %% [markdown]
# ### 4. Mudaram as pessoas ou mudou a relação?
# Um concorrente abriu no mês 7. A tabela mostra quantos, em cada 100, cancelaram em cada período. Compare quem usa e quem não usa o aplicativo.

# %%
separar_por = "usa_app"                              # Altere aqui, se quiser: "reclamacoes"

periodo = np.where(uso["mes"] <= 6, "meses 1 a 6", np.where(uso["mes"] <= 8, "meses 7 e 8", "meses 9 a 12"))
(100 * uso.pivot_table(index=separar_por, columns=periodo, values="cancelou")).round(0)

# %% [markdown]
# ### 5. Que limite de alerta usar?
# Limite frouxo avisa tarde. Limite apertado dispara sem motivo. Conte os dois erros.

# %%
limite_auc = 0.72                                    # Altere aqui: depois 0.78
limite_psi = 0.25                                    # Altere aqui: depois 0.10
seguidos = 1                                         # Altere aqui: 1 ou 2 meses seguidos para agir

fora = (painel["AUC"] < limite_auc) | (painel["PSI dos dias sem comprar"] > limite_psi)
agir = fora.rolling(seguidos).sum() == seguidos
print("Meses fora do limite:", painel.index[fora].tolist())
print("Primeiro mês de ação:", next(iter(painel.index[agir]), "nenhum"))
print("Alarmes falsos (antes do mês 7):", agir[agir.index < 7].sum())

# %% [markdown]
# ### 6. Campeão e desafiante
# O desafiante aprende com meses recentes. Os dois fazem a mesma prova: os meses 11 e 12, que nenhum viu.

# %%
meses_de_treino = [9, 10]                            # Altere aqui: depois list(range(1, 11))

treino, prova = uso[uso["mes"].isin(meses_de_treino)], uso[uso["mes"] >= 11]
assert max(meses_de_treino) < 11, "Os meses 11 e 12 são a prova: não podem entrar no treino"
print(f"Modelo em uso: AUC {auc(modelo, prova):.2f}")
print(f"Desafiante, com {len(treino)} registros: AUC {auc(treinar(treino), prova):.2f}")

# %% [markdown]
# **Registro da troca:**
#
# > Data: ____. Motivo: ____. Dados usados: ____. AUC na mesma prova: ____ contra ____. Decisão: ____.
#
# ## Nível 3 – Desafio
# ### 7. Quando a ação esconde o acerto
# Nos meses 1 a 6, o modelo ia bem. Imagine que a equipe ligou para todos os avisados e segurou uma parte deles. No fim do mês, o que o relatório diria? E se uma parte dos avisados, sorteada, ficasse sem a ligação?

# %%
segurou = 0.60                                       # Altere aqui: de 0 a 1, a fração que desistiu de sair depois da ligação
sem_ligacao = 0.20                                   # Altere aqui: a fração sorteada para não receber a ligação

sorteio = np.random.default_rng(7)
d = uso[uso["mes"] <= 6].copy()
d["risco"] = modelo.predict_proba(d[x])[:, 1]
avisado = d["risco"] >= 0.222
ligou = avisado & (sorteio.random(len(d)) >= sem_ligacao)
d["relatorio"] = np.where(ligou & (sorteio.random(len(d)) < segurou), 0, d["cancelou"])
print("Dos avisados, quantos por cento cancelaram:")
print(f"  se ninguém tivesse ligado:        {100 * d.loc[avisado, 'cancelou'].mean():.0f}%")
print(f"  entre os que receberam a ligação: {100 * d.loc[ligou, 'relatorio'].mean():.0f}%")
print(f"  entre os sorteados sem ligação:   {100 * d.loc[avisado & ~ligou, 'relatorio'].mean():.0f}%  ({(avisado & ~ligou).sum()} clientes)")
print(f"AUC de verdade: {roc_auc_score(d['cancelou'], d['risco']):.2f} | AUC do relatório: {roc_auc_score(d['relatorio'], d['risco']):.2f}")

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 2:** a AUC fica entre 0,75 e 0,83 nos seis primeiros meses e cai para 0,69 no mês 8. O PSI vai de zero para 0,07 no mês 7 e 0,17 no mês 8. Nenhuma mensagem de erro apareceu.
# - **Item 3:** `compras_mes` **não** dá alerta: o PSI nunca passa de 0,05. Só `dias_sem_comprar` se mexe. O PSI de `usa_app` é zero o ano todo, e é aí que mora o perigo: veja o item 4.
# - **Item 4:** mudaram as duas coisas. Antes, quem usava o aplicativo cancelava menos (9 contra 12 em cada 100). Depois, cancela **mais** (29 contra 19). A quantidade de pessoas que usam o aplicativo não mudou, e por isso o PSI não viu nada. Só os acertos mostram esse tipo de mudança.
# - **Item 5:** com 0,72 e 0,25, a ação começa no mês 8, sem alarme falso. Com 0,78 e 0,10, há três alarmes falsos, e o primeiro já no mês 1. Exigindo dois meses seguidos com os limites apertados, os alarmes falsos somem, e a ação começa no mês 7. Cuidado: esses limites foram ajustados olhando o ano inteiro. Na vida real, são definidos **antes**.
# - **Item 6:** com os meses 1 a 10, a AUC é de 0,66: melhor que o modelo em uso (0,63), mas **pior** que só com os meses 9 e 10 (0,69). São cinco vezes mais registros, só que a maioria descreve um mundo que acabou.
# - **Item 7:** sem ligações, 43% dos avisados cancelariam. Entre os que receberam a ligação, são 17%, e a AUC do relatório cai de 0,78 para 0,72: o modelo parece pior **porque a ação funcionou**. Os sorteados sem ligação mostram 42%, perto da verdade. Com `segurou = 1`, o relatório diria que nenhum dos que receberam a ligação ia sair.
#
# </details>

# %% [markdown]
# ## Para o projeto (CP5)
# 1. Completem: “Todo mês, ____ vai conferir se ____. O valor normal é ____. Se passar de ____, a primeira coisa a fazer é ____.”
# 2. Projeto sem alvo? Vigiem o tamanho dos grupos, os alertas confirmados ou o lift das regras.
