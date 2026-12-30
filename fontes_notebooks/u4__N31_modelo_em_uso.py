# %% [markdown]
# # N31 – Do notebook à rotina: salvar e usar um modelo
# **Análise Preditiva de Negócios · Aula 31 · em duplas**
#
# **Pergunta de negócio:** como a equipe de relacionamento recebe, todo mês, a lista de quem contatar?
#
# Execute as células **na ordem**, com Shift + Enter. Só mexa nas linhas marcadas com **Altere aqui**. Arquivos: `cancelamento.csv` e `clientes_mes.csv`.
#
# *Rede Aroeira é uma empresa fictícia. Os dados são sintéticos.*

# %% [markdown]
# ## Nível 1 – Executar
# ### 1. Parte A: quem cria o modelo
# O teste já cumpriu o seu papel na aula 28. Agora o modelo aprende com os 3.000 clientes.

# %%
import os
import joblib
import sklearn
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

for arquivo in ["cancelamento.csv", "clientes_mes.csv"]:
    if not os.path.exists(arquivo):      # no Colab, pede os arquivos da base
        from google.colab import files
        files.upload()

clube = pd.read_csv("cancelamento.csv")
x = ["meses_clube", "compras_mes", "dias_sem_comprar", "reclamacoes", "usa_app", "cupons_mes"]
modelo = make_pipeline(StandardScaler(), LogisticRegression()).fit(clube[x], clube["cancelou"])

# %% [markdown]
# ### 2. Guardar o caminho completo
# Junto do modelo vão a lista de colunas, o limiar, a versão e o que é normal em cada coluna.

# %%
versao = "2026-12"                                   # Altere aqui: o mês de hoje
dono = "Relacionamento"                              # Altere aqui: quem responde pelo modelo

joblib.dump({"modelo": modelo, "colunas": x, "limiar": 0.222, "versao": versao, "dono": dono,
             "scikit-learn": sklearn.__version__, "medias": clube[x].mean()}, "modelo_clube.joblib")
print("Arquivo salvo, com", os.path.getsize("modelo_clube.joblib"), "bytes")

# %% [markdown]
# ### 3. Parte B: quem usa o modelo
# **O teste de verdade.** No Colab, abra o menu *Ambiente de execução* e escolha *Reiniciar sessão*. O Python esquece tudo, mas o arquivo continua lá. Volte **direto para a célula abaixo**, sem executar as de cima. Ela funciona sozinha?
#
# *Em outro notebook ou outro dia, o arquivo não estará lá: baixe `modelo_clube.joblib` pelo painel de arquivos e envie de novo. Só abra arquivos `joblib` de origem confiável, porque eles podem executar código.*

# %%
import joblib
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

pacote = joblib.load("modelo_clube.joblib")
print("Versão", pacote["versao"], "| dono:", pacote["dono"], "| scikit-learn", pacote["scikit-learn"])
novos = pd.read_csv("clientes_mes.csv")              # chegou do sistema neste mês
dez = novos.head(10).copy()
dez["risco"] = pacote["modelo"].predict_proba(dez[pacote["colunas"]])[:, 1]
dez.round(2)

# %% [markdown]
# ## Nível 2 – Modificar
# ### 4. Conferir antes de prever
# Cada coluna tem um menor e um maior valor aceitável. Ajuste os limites. Quantos clientes a mais vão para conferência se o limite de tempo de clube cair para 60 meses? Isso faz sentido?

# %%
limites = {"meses_clube": (0, 120),                  # Altere aqui: depois teste (0, 60)
           "compras_mes": (0, 60), "dias_sem_comprar": (0, 365), "reclamacoes": (0, 50), "usa_app": (0, 1), "cupons_mes": (0, 60)}

def conferir(tabela, limites):                       # marca as linhas com valor ausente ou fora da faixa
    ruins = pd.DataFrame({c: ~tabela[c].between(menor, maior) for c, (menor, maior) in limites.items()})
    for coluna, quantos in ruins.sum().items():
        if quantos: print(f"  {coluna}: {quantos} linha(s) com problema")
    return ruins.any(axis=1)

ruins = conferir(novos, limites)
print(f"{ruins.sum()} de {len(novos)} clientes vão para conferência")
novos[ruins].head(8)

# %% [markdown]
# ### 5. A lista que a equipe consegue usar
# “Risco de 0,96” não ajuda o atendente. O motivo ajuda. Volte o limite para `(0, 120)` antes de executar.

# %%
vagas = 60                                           # Altere aqui: quantos contatos a equipe faz no mês

def motivo(c):                                       # Altere aqui, se quiser: os motivos, em palavras
    m = []
    if c["reclamacoes"] >= 2: m.append(f"{c['reclamacoes']:.0f} reclamações: resolver antes de oferecer")
    if c["dias_sem_comprar"] > 45: m.append(f"{c['dias_sem_comprar']:.0f} dias sem comprar")
    if c["meses_clube"] < 12: m.append("menos de um ano de clube")
    return "; ".join(m) or "soma de sinais fracos"

def montar_lista(bons, pacote, vagas):
    bons = bons.assign(risco=pacote["modelo"].predict_proba(bons[pacote["colunas"]])[:, 1])
    lista = bons[bons["risco"] >= pacote["limiar"]].nlargest(vagas, "risco")
    return pd.DataFrame({"prioridade": range(1, len(lista) + 1), "cliente": lista["cliente"].values, "risco": lista["risco"].round(2).values,
                         "por que está na lista": [motivo(c) for _, c in lista.iterrows()],
                         "foi contatado?": "", "o que respondeu?": "", "versão do modelo": pacote["versao"]})

lista = montar_lista(novos[~ruins], pacote, vagas)
lista.to_excel("lista_do_mes.xlsx", index=False)     # no Colab, baixe pelo painel de arquivos
print(len(lista), "clientes na planilha lista_do_mes.xlsx")
lista.head(8)

# %% [markdown]
# ### 6. O erro clássico: refazer a padronização
# Alguém salvou só o modelo e padronizou os dados do mês **com a média do próprio mês**. Nada dá erro. O que muda? Depois, imagine que o sistema enviou só quem está há 30 dias ou mais sem comprar.

# %%
minimo_de_dias = 0                                   # Altere aqui: agora 30 (só quem está há 30 dias ou mais sem comprar)

pedaco = novos[~ruins & (novos["dias_sem_comprar"] >= minimo_de_dias)]
certo = pacote["modelo"].predict_proba(pedaco[pacote["colunas"]])[:, 1]
errado = pacote["modelo"][-1].predict_proba(StandardScaler().fit_transform(pedaco[pacote["colunas"]]))[:, 1]
print(len(pedaco), "clientes | na lista, do jeito certo:", (certo >= 0.222).sum(), "| do jeito errado:", (errado >= 0.222).sum())
print("Maior diferença de risco em um cliente:", np.abs(certo - errado).max().round(2))

# %% [markdown]
# **O passo a passo de uso**, em até cinco linhas, para quem **não** sabe programar:
#
# > 1. No dia ____, abrir ____ e enviar o arquivo ____.
# > 2. ____
# > 3. ____
# > 4. Se aparecer ____, falar com ____.
#
# Peça a um colega de outro grupo que siga o texto sem a sua ajuda.
#
# ## Nível 3 – Desafio
# ### 7. Uma função para o mês inteiro, e três jeitos de quebrá-la
# A função junta tudo e **para com uma mensagem clara** quando algo está errado. Que problema ela deixa passar?

# %%
def rodar_mes(tabela):
    faltam = [c for c in pacote["colunas"] if c not in tabela.columns]
    if faltam: return f"PARE: faltam as colunas {faltam}"
    ruins = conferir(tabela, limites)
    if ruins.mean() > 0.05: return f"PARE: {ruins.mean():.0%} das linhas têm problema"
    return f"ok: {len(montar_lista(tabela[~ruins], pacote, 400))} clientes na lista"

testes = {"O arquivo normal": novos,
          "Uma coluna mudou de nome": novos.rename(columns={"reclamacoes": "qtd_reclamacoes"}),
          "Colunas em outra ordem": novos[novos.columns[::-1]],
          "Dias sem comprar veio em semanas": novos.assign(dias_sem_comprar=novos["dias_sem_comprar"] / 7)}
for nome, tabela in testes.items(): print(nome, "->", rodar_mes(tabela))

# %% [markdown]
# Um dos testes passou em silêncio e deu uma lista errada. A média de cada coluna denuncia o problema:

# %%
suspeito = testes["Dias sem comprar veio em semanas"]  # Altere aqui: outro nome da lista de testes
colunas = [c for c in pacote["colunas"] if c in suspeito]
medias = pd.DataFrame({"no treino": pacote["medias"][colunas], "no arquivo": suspeito[colunas].mean()})
medias["arquivo ÷ treino"] = medias["no arquivo"] / medias["no treino"]
medias.round(2)

# %% [markdown]
# <details><summary><b>Respostas</b> (abra só depois de tentar)</summary>
#
# - **Item 3:** funciona, porque o arquivo guarda tudo: escala, modelo, colunas e limiar. Entre os dez primeiros, só N009 passa de 0,222.
# - **Item 4:** com 120 meses, 4 clientes vão para conferência. Com 60, são 21: **17 a mais**, com tempos de clube possíveis, como 72 meses. O limite deve barrar o impossível, e não o raro.
# - **Item 5:** 41 clientes passam do limiar, menos que as 60 vagas. N048 tem 5 reclamações: primeiro resolver o problema, depois pensar em oferta.
# - **Item 6:** com o mês inteiro, a lista sobe de 41 para 46 clientes. Só com quem está há 30 dias ou mais sem comprar, ela cai de 24 para **11**. A média do pedaço virou o “normal”, e o sumiço deixou de chamar atenção. O programa não avisa nada.
# - **Passo a passo, um exemplo:** 1. No dia 2, abrir o notebook e enviar `clientes_mes.csv`. 2. Executar todas as células da Parte B. 3. Conferir as linhas com problema. 4. Baixar `lista_do_mes.xlsx` e enviar à gerente. 5. Se aparecer “PARE”, não enviar a lista e falar com o analista.
# - **Item 7:** a coluna com outro nome para a rotina. A ordem trocada não atrapalha, porque o pacote guarda a lista de colunas. Os **dias em semanas** passam em silêncio, e a lista cai de 41 para 11 clientes. Os valores cabem na faixa aceita, mas a média é só 0,13 da média do treino, cerca de um sétimo. Além da faixa, vigie a média: é o assunto do N32.
#
# </details>

# %% [markdown]
# ## Para o projeto (CP5)
# 1. Em que forma o resultado do grupo chega ao parceiro: planilha, painel, alerta ou dentro do sistema? Comecem pela mais simples.
# 2. Quem vai rodar isso quando o semestre acabar? Escrevam o nome ou o cargo no plano.
