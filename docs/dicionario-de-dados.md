# Dicionário de dados

> Arquivo gerado por `scripts/gera_dicionario.py`. Não edite aqui.

As 18 bases são **sintéticas**: foram sorteadas por computador, com semente fixa. A Rede Aroeira é uma empresa fictícia. Não use estes números como fatos sobre o mercado, o Ceará ou qualquer empresa.

- Os arquivos usam vírgula para separar colunas e **ponto** para os decimais. Nesta página, os números seguem o padrão brasileiro.
- Os códigos de cliente não correspondem a pessoas reais.
- *Encontros* conta os códigos dos slides e os notebooks.

| Base | Uma linha é… | Linhas | Encontros |
|---|---|---:|---|
| [`clientes_rfv.csv`](#clientes_rfvcsv) | um cliente | 300 | 1, 8, 9, 10, 12 |
| [`lojas.csv`](#lojascsv) | uma loja, em um mês típico | 120 | 4, 7, 8 |
| [`lojas_bruta.csv`](#lojas_brutacsv) | uma loja, com registros repetidos | 123 | 2, 3 |
| [`vendas_mensais.csv`](#vendas_mensaiscsv) | um mês da rede | 72 | 4, 5 |
| [`crediario.csv`](#crediariocsv) | um cliente do crediário | 1.000 | 6 |
| [`cancelamento.csv`](#cancelamentocsv) | um participante do clube | 3.000 | 6, 7, 8, 14, 15, 16 |
| [`lojas_perfil.csv`](#lojas_perfilcsv) | uma loja | 24 | 10 |
| [`entregas.csv`](#entregascsv) | um ponto de entrega | 400 | 11 |
| [`municipios.csv`](#municipioscsv) | um município **fictício** | 184 | 9, 11, 12 |
| [`vendas_diarias.csv`](#vendas_diariascsv) | um dia de uma loja | 364 | 12 |
| [`transacoes.csv`](#transacoescsv) | uma compra no cartão | 10.000 | 13 |
| [`cestas.csv`](#cestascsv) | um item de uma cesta | 2.880 | 9, 13 |
| [`previsto_realizado.csv`](#previsto_realizadocsv) | um mês de 2026 | 12 | 15 |
| [`estoque_lojas.csv`](#estoque_lojascsv) | uma loja | 10 | 15 |
| [`clientes_mes.csv`](#clientes_mescsv) | um participante do clube, no mês | 400 | 16 |
| [`clube_em_uso.csv`](#clube_em_usocsv) | um participante do clube em um mês | 18.000 | 16 |
| [`credito_regioes.csv`](#credito_regioescsv) | um pedido de crédito | 4.000 | 17 |
| [`pesquisa_sem_nome.csv`](#pesquisa_sem_nomecsv) | uma pessoa fictícia | 1.000 | 17 |

## clientes_rfv.csv

Cada linha é um cliente. Gerada por `scripts/gera_aula18.py`.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `cliente` | Código do cliente | 300 valores diferentes | 0 |
| `recencia_dias` | Dias desde a última compra | 1 a 287 | 0 |
| `compras_ano` | Compras em 12 meses | 1 a 36 | 0 |
| `valor_ano` | Total gasto em 12 meses, em R$ | 50 a 6.681,5 | 0 |

## lojas.csv

Cada linha é uma loja, em um mês típico. Gerada por `scripts/gera_bases_unidade02.py`. Área e vagas repetem quase a mesma informação, de propósito (aula 7).

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `loja` | Código da loja | 120 valores diferentes | 0 |
| `area_m2` | Área de venda, em m² | 60 a 400 | 0 |
| `vagas` | Vagas de estacionamento | 2 a 36 | 0 |
| `fluxo_dia` | Pessoas que passam em frente, por dia | 100 a 870 | 0 |
| `divulgacao_mil` | Verba mensal de divulgação, em R$ mil | 0,5 a 17,4 | 0 |
| `tipo_ponto` | `rua` ou `shopping` | `rua`, `shopping` | 0 |
| `idade_gerente` | Idade do gerente, em anos | 24 a 59 | 0 |
| `dist_praia_km` | Distância até a praia, em km | 0,5 a 15 | 0 |
| `faturamento_mil` | **Alvo.** Faturamento de um mês típico, em R$ mil | 64,9 a 356,7 | 0 |

## lojas_bruta.csv

Cada linha é uma loja, com registros repetidos. Gerada por `scripts/gera_bases_unidade02.py`. É `lojas.csv` com problemas plantados para a aula de preparação: 9 vazios em `fluxo_dia`, 3 linhas repetidas, `tipo_ponto` escrito de formas diferentes e um faturamento com um zero a mais.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `loja` | Código da loja | 120 valores diferentes | 0 |
| `area_m2` | Área de venda, em m² | 60 a 400 | 0 |
| `vagas` | Vagas de estacionamento | 2 a 36 | 0 |
| `fluxo_dia` | Pessoas que passam em frente, por dia | 100 a 799 | 9 |
| `divulgacao_mil` | Verba mensal de divulgação, em R$ mil | 0,5 a 17,4 | 0 |
| `tipo_ponto` | `rua` ou `shopping` | `rua`, `shopping`, `Shopping `, `RUA` | 0 |
| `idade_gerente` | Idade do gerente, em anos | 24 a 59 | 0 |
| `dist_praia_km` | Distância até a praia, em km | 0,5 a 15 | 0 |
| `faturamento_mil` | **Alvo.** Faturamento de um mês típico, em R$ mil | 64,9 a 1.812 | 0 |

## vendas_mensais.csv

Cada linha é um mês da rede. Gerada por `scripts/gera_bases_unidade02.py`.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `mes` | Primeiro dia do mês | 2021-01-01 a 2026-12-01 | 0 |
| `vendas_mil` | **Alvo.** Vendas da rede, em R$ mil | 370,3 a 974,3 | 0 |
| `campanha` | 1 = houve campanha; 0 = não houve | 0 a 1 | 0 |

## crediario.csv

Cada linha é um cliente do crediário. Gerada por `scripts/gera_bases_unidade02.py`.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `cliente` | Código do cliente | 1.000 valores diferentes | 0 |
| `atraso_dias` | Atraso médio até aqui, em dias | 0 a 90 | 0 |
| `renda_comprometida` | Parte da renda comprometida com dívidas, em % | 1,1 a 86,5 | 0 |
| `meses_cadastro` | Meses de cadastro | 1 a 120 | 0 |
| `inadimplente` | **Alvo.** 1 = não pagou; 0 = pagou | 0 a 1 | 0 |

## cancelamento.csv

Cada linha é um participante do clube. Gerada por `scripts/gera_bases_unidade02.py`. Classe rara: poucos cancelam.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `cliente` | Código do cliente | 3.000 valores diferentes | 0 |
| `meses_clube` | Meses como participante do clube | 1 a 72 | 0 |
| `compras_mes` | Compras no último mês | 0 a 12 | 0 |
| `dias_sem_comprar` | Dias desde a última compra | 0 a 119 | 0 |
| `reclamacoes` | Reclamações registradas | 0 a 4 | 0 |
| `usa_app` | 1 = usa o aplicativo; 0 = não usa | 0 a 1 | 0 |
| `cupons_mes` | Cupons usados no mês | 0 a 7 | 0 |
| `cancelou` | **Alvo.** 1 = cancelou; 0 = ficou | 0 a 1 | 0 |

## lojas_perfil.csv

Cada linha é uma loja. Gerada por `scripts/gera_bases_unidade03.py`. Os percentuais não somam 100: há outras categorias, e o fim de semana é outra medida.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `loja` | Código da loja | 24 valores diferentes | 0 |
| `alimentos` | % das vendas em alimentos | 26,1 a 57 | 0 |
| `bebidas` | % das vendas em bebidas | 7,3 a 38,3 | 0 |
| `limpeza` | % das vendas em limpeza | 4,5 a 31 | 0 |
| `praia` | % das vendas em artigos de praia | 0,5 a 22,4 | 0 |
| `fim_de_semana` | % das vendas feitas no fim de semana | 7,2 a 52,7 | 0 |

## entregas.csv

Cada linha é um ponto de entrega. Gerada por `scripts/gera_bases_unidade03.py`. Coordenadas a partir do centro de distribuição. Não são endereços reais.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `entrega` | Código da entrega | 400 valores diferentes | 0 |
| `leste_km` | Quilômetros a leste (negativo = oeste) | -9,19 a 9,09 | 0 |
| `norte_km` | Quilômetros ao norte (negativo = sul) | -2,73 a 10,4 | 0 |

## municipios.csv

Cada linha é um município fictício. Gerada por `scripts/gera_bases_unidade03.py`. São 184, como no Ceará, mas nenhum valor descreve um município real.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `municipio` | Código do município | 184 valores diferentes | 0 |
| `renda_media` | Renda média, em R$ | 500 a 2.588 | 0 |
| `anos_estudo` | Anos médios de estudo | 4,8 a 11,3 | 0 |
| `internet_pct` | Casas com internet, em % | 32,5 a 88 | 0 |
| `saneamento_pct` | Casas com saneamento, em % | 11,5 a 87,3 | 0 |
| `populacao_mil` | População, em mil | 2,6 a 160,8 | 0 |
| `empresas` | Número de empresas | 34 a 3.818 | 0 |
| `frota_mil` | Veículos, em mil | 0,8 a 61 | 0 |
| `leitos_turismo` | Leitos de hospedagem | 6 a 1.171 | 0 |

## vendas_diarias.csv

Cada linha é um dia de uma loja. Gerada por `scripts/gera_bases_unidade03.py`. Seis dias foram postos fora do padrão, de propósito.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `data` | Dia | 2026-01-05 a 2027-01-03 | 0 |
| `vendas_mil` | Vendas do dia, em R$ mil | 0 a 205 | 0 |

## transacoes.csv

Cada linha é uma compra no cartão. Gerada por `scripts/gera_bases_unidade03.py`. `fraude` só é conhecida depois. Serve para conferir os alertas, e não para criá-los.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `compra` | Código da compra | 10.000 valores diferentes | 0 |
| `valor` | Valor, em R$ | 7,64 a 1.259,55 | 0 |
| `hora` | Hora do dia, em decimal (14,5 = 14h30) | 0 a 23,9 | 0 |
| `distancia_km` | Distância da casa do cliente à loja, em km | 0 a 54,9 | 0 |
| `compras_no_dia` | Compras do cartão no mesmo dia | 1 a 6 | 0 |
| `fraude` | 1 = fraude confirmada; 0 = normal | 0 a 1 | 0 |

## cestas.csv

Cada linha é um item de uma cesta. Gerada por `scripts/gera_bases_unidade03.py`. Uma cesta ocupa várias linhas: são 1.000 cestas.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `cesta` | Número da cesta | 1 a 1.000 | 0 |
| `item` | Produto | 11 valores diferentes | 0 |

## previsto_realizado.csv

Cada linha é um mês de 2026. Gerada por `scripts/gera_bases_unidade04.py`. Previsão do SARIMA com campanha, sempre um mês à frente.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `mes` | Primeiro dia do mês | 2026-01-01 a 2026-12-01 | 0 |
| `previsto_mil` | Vendas previstas, em R$ mil | 660,3 a 1.039,6 | 0 |
| `realizado_mil` | Vendas realizadas, em R$ mil | 671,4 a 974,3 | 0 |

## estoque_lojas.csv

Cada linha é uma loja. Gerada por `scripts/gera_bases_unidade04.py`. Os nomes são de bairros de Fortaleza, mas as lojas e os números são inventados.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `loja` | Loja | 10 valores diferentes | 0 |
| `estoque` | Unidades de água de coco em estoque | 62 a 645 | 0 |
| `venda_prevista_dia` | Venda prevista por dia, em unidades | 19 a 57 | 0 |

## clientes_mes.csv

Cada linha é um participante do clube, no mês. Gerada por `scripts/gera_bases_unidade04.py`. Arquivo que chega para o modelo em uso. Traz 4 linhas com erro plantado: 2 vazios em `compras_mes`, um número negativo de dias e 640 meses de clube.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `cliente` | Código do cliente | 400 valores diferentes | 0 |
| `meses_clube` | Meses como participante do clube | 1 a 640 | 0 |
| `compras_mes` | Compras no último mês | 0 a 9 | 2 |
| `dias_sem_comprar` | Dias desde a última compra | -4 a 78 | 0 |
| `reclamacoes` | Reclamações registradas | 0 a 5 | 0 |
| `usa_app` | 1 = usa o aplicativo; 0 = não usa | 0 a 1 | 0 |
| `cupons_mes` | Cupons usados no mês | 0 a 5 | 0 |

## clube_em_uso.csv

Cada linha é um participante do clube em um mês. Gerada por `scripts/gera_bases_unidade04.py`. São 1.500 linhas por mês. A partir do mês 7, um concorrente muda o comportamento dos clientes. Não há código de cliente: linhas iguais são pessoas diferentes.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `mes` | Mês de uso do modelo | 1 a 12 | 0 |
| `meses_clube` | Meses como participante do clube | 1 a 72 | 0 |
| `compras_mes` | Compras no último mês | 0 a 11 | 0 |
| `dias_sem_comprar` | Dias desde a última compra | 0 a 120 | 0 |
| `reclamacoes` | Reclamações registradas | 0 a 6 | 0 |
| `usa_app` | 1 = usa o aplicativo; 0 = não usa | 0 a 1 | 0 |
| `cupons_mes` | Cupons usados no mês | 0 a 9 | 0 |
| `cancelou` | 1 = cancelou; 0 = ficou. Só é conhecido depois | 0 a 1 | 0 |

## credito_regioes.csv

Cada linha é um pedido de crédito. Gerada por `scripts/gera_bases_unidade04.py`. Regiões fictícias. O histórico marcou como inadimplente parte dos bons pagadores da região B, para mostrar um viés nos dados.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `regiao` | `A` ou `B` | `A`, `B` | 0 |
| `renda` | Renda mensal, em R$ | 518 a 10.179 | 0 |
| `atraso_dias` | Atraso médio até aqui, em dias | 0 a 87 | 0 |
| `meses_emprego` | Meses no emprego atual | 1 a 246 | 0 |
| `distancia_centro_km` | Distância até o centro, em km. Denuncia a região | 0,5 a 22,3 | 0 |
| `marcado_inadimplente` | **Alvo usado no treino.** 1 = marcado como inadimplente | 0 a 1 | 0 |
| `pagou_de_fato` | 1 = pagou de fato. Na vida real, não estaria disponível | 0 a 1 | 0 |

## pesquisa_sem_nome.csv

Cada linha é uma pessoa fictícia. Gerada por `scripts/gera_bases_unidade04.py`. Mostra que tirar o nome não basta para anonimizar.

| Coluna | O que é | Valores | Vazios |
|---|---|---|---:|
| `bairro` | Bairro fictício | 40 valores diferentes | 0 |
| `sexo` | `F` ou `M` | `F`, `M` | 0 |
| `idade` | Idade, em anos | 18 a 79 | 0 |
| `renda` | Renda mensal, em R$ | 540 a 10.350 | 0 |
