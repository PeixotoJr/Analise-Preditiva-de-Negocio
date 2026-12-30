"""Gera docs/dicionario-de-dados.md: descrições escritas aqui, números lidos de datasets/. Uso na raiz: python scripts/gera_dicionario.py
Para com erro se uma base ou coluna estiver sem descrição."""
import pathlib
import sys

import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from catalogo import RAIZ, bases_por_encontro

CLUBE = {"meses_clube": "Meses como participante do clube", "compras_mes": "Compras no último mês", "dias_sem_comprar": "Dias desde a última compra",
         "reclamacoes": "Reclamações registradas", "usa_app": "1 = usa o aplicativo; 0 = não usa", "cupons_mes": "Cupons usados no mês"}
LOJA = {"loja": "Código da loja", "area_m2": "Área de venda, em m²", "vagas": "Vagas de estacionamento", "fluxo_dia": "Pessoas que passam em frente, por dia",
        "divulgacao_mil": "Verba mensal de divulgação, em R$ mil", "tipo_ponto": "`rua` ou `shopping`", "idade_gerente": "Idade do gerente, em anos",
        "dist_praia_km": "Distância até a praia, em km", "faturamento_mil": "**Alvo.** Faturamento de um mês típico, em R$ mil"}
# base: (o que é uma linha, script gerador, observação, colunas)
B = {
 "clientes_rfv": ("um cliente", "gera_aula18.py", "", {"cliente": "Código do cliente", "recencia_dias": "Dias desde a última compra", "compras_ano": "Compras em 12 meses", "valor_ano": "Total gasto em 12 meses, em R$"}),
 "lojas": ("uma loja, em um mês típico", "gera_bases_unidade02.py", "Área e vagas repetem quase a mesma informação, de propósito (aula 7).", LOJA),
 "lojas_bruta": ("uma loja, com registros repetidos", "gera_bases_unidade02.py", "É `lojas.csv` com problemas plantados para a aula de preparação: 9 vazios em `fluxo_dia`, 3 linhas repetidas, `tipo_ponto` escrito de formas diferentes e um faturamento com um zero a mais.", LOJA),
 "vendas_mensais": ("um mês da rede", "gera_bases_unidade02.py", "", {"mes": "Primeiro dia do mês", "vendas_mil": "**Alvo.** Vendas da rede, em R$ mil", "campanha": "1 = houve campanha; 0 = não houve"}),
 "crediario": ("um cliente do crediário", "gera_bases_unidade02.py", "", {"cliente": "Código do cliente", "atraso_dias": "Atraso médio até aqui, em dias", "renda_comprometida": "Parte da renda comprometida com dívidas, em %", "meses_cadastro": "Meses de cadastro", "inadimplente": "**Alvo.** 1 = não pagou; 0 = pagou"}),
 "cancelamento": ("um participante do clube", "gera_bases_unidade02.py", "Classe rara: poucos cancelam.", {"cliente": "Código do cliente", **CLUBE, "cancelou": "**Alvo.** 1 = cancelou; 0 = ficou"}),
 "lojas_perfil": ("uma loja", "gera_bases_unidade03.py", "Os percentuais não somam 100: há outras categorias, e o fim de semana é outra medida.", {"loja": "Código da loja", "alimentos": "% das vendas em alimentos", "bebidas": "% das vendas em bebidas", "limpeza": "% das vendas em limpeza", "praia": "% das vendas em artigos de praia", "fim_de_semana": "% das vendas feitas no fim de semana"}),
 "entregas": ("um ponto de entrega", "gera_bases_unidade03.py", "Coordenadas a partir do centro de distribuição. Não são endereços reais.", {"entrega": "Código da entrega", "leste_km": "Quilômetros a leste (negativo = oeste)", "norte_km": "Quilômetros ao norte (negativo = sul)"}),
 "municipios": ("um município **fictício**", "gera_bases_unidade03.py", "São 184, como no Ceará, mas nenhum valor descreve um município real.", {"municipio": "Código do município", "renda_media": "Renda média, em R$", "anos_estudo": "Anos médios de estudo", "internet_pct": "Casas com internet, em %", "saneamento_pct": "Casas com saneamento, em %", "populacao_mil": "População, em mil", "empresas": "Número de empresas", "frota_mil": "Veículos, em mil", "leitos_turismo": "Leitos de hospedagem"}),
 "vendas_diarias": ("um dia de uma loja", "gera_bases_unidade03.py", "Seis dias foram postos fora do padrão, de propósito.", {"data": "Dia", "vendas_mil": "Vendas do dia, em R$ mil"}),
 "transacoes": ("uma compra no cartão", "gera_bases_unidade03.py", "`fraude` só é conhecida depois. Serve para conferir os alertas, e não para criá-los.", {"compra": "Código da compra", "valor": "Valor, em R$", "hora": "Hora do dia, em decimal (14,5 = 14h30)", "distancia_km": "Distância da casa do cliente à loja, em km", "compras_no_dia": "Compras do cartão no mesmo dia", "fraude": "1 = fraude confirmada; 0 = normal"}),
 "cestas": ("um item de uma cesta", "gera_bases_unidade03.py", "Uma cesta ocupa várias linhas: são 1.000 cestas.", {"cesta": "Número da cesta", "item": "Produto"}),
 "previsto_realizado": ("um mês de 2026", "gera_bases_unidade04.py", "Previsão do SARIMA com campanha, sempre um mês à frente.", {"mes": "Primeiro dia do mês", "previsto_mil": "Vendas previstas, em R$ mil", "realizado_mil": "Vendas realizadas, em R$ mil"}),
 "estoque_lojas": ("uma loja", "gera_bases_unidade04.py", "Os nomes são de bairros de Fortaleza, mas as lojas e os números são inventados.", {"loja": "Loja", "estoque": "Unidades de água de coco em estoque", "venda_prevista_dia": "Venda prevista por dia, em unidades"}),
 "clientes_mes": ("um participante do clube, no mês", "gera_bases_unidade04.py", "Arquivo que chega para o modelo em uso. Traz 4 linhas com erro plantado: 2 vazios em `compras_mes`, um número negativo de dias e 640 meses de clube.", {"cliente": "Código do cliente", **CLUBE}),
 "clube_em_uso": ("um participante do clube em um mês", "gera_bases_unidade04.py", "São 1.500 linhas por mês. A partir do mês 7, um concorrente muda o comportamento dos clientes. Não há código de cliente: linhas iguais são pessoas diferentes.", {"mes": "Mês de uso do modelo", **CLUBE, "cancelou": "1 = cancelou; 0 = ficou. Só é conhecido depois"}),
 "credito_regioes": ("um pedido de crédito", "gera_bases_unidade04.py", "Regiões fictícias. O histórico marcou como inadimplente parte dos bons pagadores da região B, para mostrar um viés nos dados.", {"regiao": "`A` ou `B`", "renda": "Renda mensal, em R$", "atraso_dias": "Atraso médio até aqui, em dias", "meses_emprego": "Meses no emprego atual", "distancia_centro_km": "Distância até o centro, em km. Denuncia a região", "marcado_inadimplente": "**Alvo usado no treino.** 1 = marcado como inadimplente", "pagou_de_fato": "1 = pagou de fato. Na vida real, não estaria disponível"}),
 "pesquisa_sem_nome": ("uma pessoa fictícia", "gera_bases_unidade04.py", "Mostra que tirar o nome não basta para anonimizar.", {"bairro": "Bairro fictício", "sexo": "`F` ou `M`", "idade": "Idade, em anos", "renda": "Renda mensal, em R$"}),
}


def num(v):
    s = f"{v:,.2f}".rstrip("0").rstrip(".") if isinstance(v, float) else f"{v:,}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def valores(s):
    if s.dtype.kind in "if":
        return f"{num(s.min().item())} a {num(s.max().item())}"
    u = s.dropna().unique()
    if s.name in ("mes", "data"):
        return f"{u.min()} a {u.max()}"
    return ", ".join(f"`{x}`" for x in u) if len(u) <= 4 else f"{num(len(u))} valores diferentes"


def texto():
    arquivos = {f.stem for f in (RAIZ / "datasets").glob("*.csv")}
    assert arquivos == set(B), f"bases sem descrição ou descrição sem base: {arquivos ^ set(B)}"
    uso = bases_por_encontro()
    o = ["# Dicionário de dados", "", "> Arquivo gerado por `scripts/gera_dicionario.py`. Não edite aqui.", "",
         "As 18 bases são **sintéticas**: foram sorteadas por computador, com semente fixa. A Rede Aroeira é uma empresa fictícia. Não use estes números como fatos sobre o mercado, o Ceará ou qualquer empresa.", "",
         "- Os arquivos usam vírgula para separar colunas e **ponto** para os decimais. Nesta página, os números seguem o padrão brasileiro.",
         "- Os códigos de cliente não correspondem a pessoas reais.", "- *Encontros* conta os códigos dos slides e os notebooks.", "", "| Base | Uma linha é… | Linhas | Encontros |", "|---|---|---:|---|"]
    det = []
    for nome, (linha, script, obs, cols) in B.items():
        d = pd.read_csv(RAIZ / "datasets" / f"{nome}.csv")
        assert list(d.columns) == list(cols), f"{nome}: colunas {set(d.columns) ^ set(cols)}"
        enc = ", ".join(str(n) for n, b in uso.items() if f"{nome}.csv" in b)
        o.append(f"| [`{nome}.csv`](#{nome}csv) | {linha} | {num(len(d))} | {enc} |")
        det += ["", f"## {nome}.csv", "", f"Cada linha é {linha.replace('**', '')}. Gerada por `scripts/{script}`." + (f" {obs}" if obs else ""), "", "| Coluna | O que é | Valores | Vazios |", "|---|---|---|---:|"]
        det += [f"| `{c}` | {t} | {valores(d[c])} | {int(d[c].isna().sum())} |" for c, t in cols.items()]
    return "\n".join(o + det) + "\n"


if __name__ == "__main__":
    (RAIZ / "docs/dicionario-de-dados.md").write_text(texto(), encoding="utf-8")
    print("docs/dicionario-de-dados.md:", len(B), "bases")
