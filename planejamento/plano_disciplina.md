# Plano da disciplina

**Análise Preditiva de Negócios (G504)** · Universidade de Fortaleza · Prof. Me. Júlio Peixoto

Complementa o Plano de Ensino oficial (2024.2) e não o substitui.

## 1. Pergunta norteadora

> **Como transformar dados em modelos preditivos capazes de resolver problemas reais de negócios?**

O aluno deve terminar o curso capaz de formular um problema, preparar os dados, escolher e avaliar uma técnica e recomendar uma decisão.

## 2. Decisões que orientam este plano

| Tema | Decisão |
|---|---|
| Carga horária | 72 h: 36 teóricas + 36 práticas |
| Formato | 36 aulas de 2 h, em 18 pares |
| Nota | Única (AV3) = Atividade Vivencial |
| Exercícios, listas e quizzes | Formativos, sem nota |
| Natureza | Componente de extensão, modalidade prestação de serviço |

## 3. Unidades

| Unidade | Aulas | Horas | Resultado esperado | No projeto |
|---|---|---:|---|---|
| I – Fundamentos e CRISP-DM | 1 a 4 | 8 | Formular um problema tratável com dados | Problema definido (CP1) |
| II – Modelagem supervisionada | 5 a 15 | 22 | Prever valores, séries e classes com validação correta | Dados prontos (CP2 e CP3) |
| III – Aprendizado não supervisionado | 16 a 26 | 22 | Encontrar grupos, estruturas, anomalias e associações | Modelos (CP4) |
| IV – Estratégia e implementação | 27 a 36 | 20 | Transformar resultado em decisão, com ética | Avaliação, implementação e entrega (CP5 e final) |

## 4. Pré-requisitos

- Estatística básica: média, desvio padrão, correlação e gráficos.
- Python: **não é exigido domínio prévio**. A aula 2 faz o primeiro contato com o Google Colab, e os notebooks trazem o código comentado.

## 5. Estratégia de avaliação

### 5.1 Composição da nota (AV3)

A distribuição interna dos pontos é uma **proposta**. Os pesos 60/30/10 são os do roteiro atual. Os descritores de cada nível estão em `atividade_vivencial/rubrica_avaliacao.md`.

| Componente | Critério | Pontos |
|---|---|---:|
| **Relatório + Canvas (60)** | Entendimento do negócio | 10 |
| | Entendimento dos dados | 8 |
| | Preparação dos dados | 8 |
| | Modelagem | 12 |
| | Avaliação | 10 |
| | Implementação | 6 |
| | Machine Learning Canvas | 6 |
| **Vídeo (30)** | Demonstração da solução | 8 |
| | Clareza na apresentação do CRISP-DM | 6 |
| | Explicação técnica | 7 |
| | Insights | 5 |
| | Conclusões | 4 |
| **Participação (10)** | Checkpoints entregues no prazo | 4 |
| | Envolvimento nas atividades | 3 |
| | Avaliação entre pares | 3 |
| **Total** | | **100** |

Cada critério recebe 100%, 80%, 60%, 30% ou 0% dos seus pontos.

**Exemplo.** Relatório com 80% dos pontos, vídeo com 60% e participação com 100%: 48 + 18 + 10 = 76 pontos, ou nota 7,6.

### 5.2 O que é avaliado na modelagem

Avalia-se a **adequação da técnica ao problema**, não o número de algoritmos nem a métrica mais alta. Um modelo simples, bem justificado e bem validado pode receber a pontuação máxima.

| Tipo de projeto | Evidência esperada |
|---|---|
| Regressão e classificação | Erro em dados de teste e comparação com uma referência simples |
| Séries temporais | Validação temporal e comparação com a previsão ingênua |
| Agrupamento | Silhueta, estabilidade e utilidade dos segmentos |
| PCA | Variância explicada e interpretação dos componentes |
| Anomalias | Revisão de casos sinalizados e taxa de alertas viável |
| Associação | Suporte, confiança, lift e ação comercial possível |

### 5.3 Checkpoints

Não têm nota própria. A entrega no prazo compõe a participação, e a devolutiva melhora o relatório final.

| Checkpoint | Aula | Produto | Canvas | Devolutiva |
|---|---:|---|---|---|
| CP1 | 4 | Ficha do problema, com parceiro externo e verificação de LGPD | v1 | Até o par 3 |
| CP2 | 7 | Base, dicionário e análise exploratória | – | Até o par 5 |
| CP3 | 15 | Base preparada, técnica justificada e modelo de referência | v2 | Até o par 9 |
| CP4 | 26 | Modelos, parâmetros e justificativas | v3 | Até o par 14 |
| CP5 | 32 | Relatório de avaliação e plano de implementação | – | Até o par 17 |
| Final | 35 | Relatório, Canvas e vídeo | v4 | Na apresentação |

Projetos **não supervisionados** entregam no CP3 um perfil descritivo da base no lugar do modelo de referência.

### 5.4 Avaliação formativa

- **Exercício de fixação:** um por aula, corrigido em sala.
- **Listas e quizzes:** um conjunto por unidade, com questões discursivas no estilo do ENADE e padrão de resposta.
- **Notebooks:** devolutiva por amostragem, com foco na interpretação.

### 5.5 Aprovação

- Nota mínima: **6,0**.
- Frequência mínima: **75%**, ou 54 das 72 h (27 de 36 aulas). Um aluno pode faltar a, no máximo, 9 aulas, ou quatro pares completos.

### 5.6 Tempo das apresentações

As aulas 35 e 36 comportam cerca de **12 grupos**, com 15 min cada (vídeo, demonstração e perguntas): oito na aula 35 e quatro na 36, que também recebe a devolutiva. Com mais grupos, reduza o tempo de cada um ou inicie na aula 34.

## 6. Extensão

A disciplina é 100% extensionista. Por isso o projeto prevê três contatos com o público externo:

1. **Início (até o CP1):** conversa para entender o problema.
2. **Meio (até o CP4):** validação dos resultados parciais.
3. **Fim (aula 36):** devolutiva em linguagem simples, com registro.

Pode ser uma empresa, associação, órgão público ou empreendedor. Quem usar só dados públicos também deve indicar um beneficiário e fazer a devolutiva.

## 7. Dados

São 18 bases em `datasets/`, todas **sintéticas** e geradas com semente fixa. As principais:

| Base | Conteúdo | Aulas |
|---|---|---|
| `clientes_rfv.csv` | 300 clientes: última compra, frequência e valor | 1, 2, 16 a 20, 23 |
| `lojas.csv` e `lojas_bruta.csv` | 120 lojas, na versão limpa e na versão com problemas | 4 a 7, 14, 15 |
| `vendas_mensais.csv` | 72 meses de vendas, com campanhas | 8 a 10 |
| `crediario.csv` | 1.000 clientes do crediário | 11, 12 |
| `cancelamento.csv` | 3.000 clientes do clube, com 288 cancelamentos | 12 a 15, 28, 31, 32 |
| `lojas_perfil.csv` e `entregas.csv` | Perfil de 24 lojas e 400 pontos de entrega | 20, 21 |
| `municipios.csv` | 184 municípios **fictícios** | 17, 22, 23 |
| `vendas_diarias.csv` e `transacoes.csv` | Vendas de 364 dias e 10.000 compras no cartão | 24, 25 |
| `cestas.csv` | 1.000 cestas de compras | 17, 26 |

As outras seis servem às aulas 29 a 33. As colunas de cada base estão em `docs/dicionario-de-dados.md`.

A **Rede Aroeira** é uma empresa fictícia. Dados públicos do Ceará entram no projeto dos grupos, e não nas aulas.

## 8. Bibliografia

Ver `referencias/bibliografia.md`.
