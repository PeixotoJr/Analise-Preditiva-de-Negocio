# Atividade Vivencial – Roteiro do projeto

**Análise Preditiva de Negócios (G504)** · Universidade de Fortaleza · Prof. Me. Júlio Peixoto

## 1. O desafio

Seu grupo vai usar dados para ajudar uma organização a tomar uma decisão melhor. O trabalho dura o semestre inteiro e vale **toda a nota (AV3)**.

> **Pergunta que guia o projeto:** como transformar dados em modelos capazes de resolver um problema real de negócio?

A disciplina é de **extensão**: o resultado deve ser útil a alguém de fora da universidade e ser devolvido a essa pessoa ou organização.

## 2. Regras essenciais

| Item | Regra |
|---|---|
| Grupo | 3 a 5 integrantes |
| Problema | Real, com relação com o Ceará |
| Dados | Abertos ou de uma organização, com autorização |
| Método | CRISP-DM, da primeira à última fase |
| Técnica | Escolhida pelo grupo e justificada pelo problema |
| Beneficiário externo | Obrigatório indicar; parceria formal é recomendada |
| Devolutiva | Obrigatória, até a aula 36 |

**Não é preciso usar várias técnicas.** Um modelo simples, bem justificado e bem avaliado pode receber a nota máxima.

## 3. O que entregar

| Entrega | Formato | Peso |
|---|---|---:|
| Relatório técnico | Modelo Word, 15 a 25 páginas sem anexos | 60% (com o Canvas) |
| Machine Learning Canvas | Uma página, versão 4 | – |
| Vídeo | 5 a 8 minutos, com gravação de tela | 30% |
| Participação | Checkpoints, atividades e avaliação entre pares | 10% |

Também são obrigatórios, dentro dos 60% do relatório:

- **código:** notebook que roda do início ao fim;
- **publicação no Dream Shaper**, com a estrutura do relatório;
- **registro da devolutiva** ao beneficiário.

**O relatório é escrito aos poucos.** Cada checkpoint completa um capítulo do mesmo arquivo. Não deixe para o fim.

## 4. Calendário

| Marco | Aula | O que entregar |
|---|---:|---|
| CP1 | 4 | Capítulo 1 e Canvas v1 |
| CP2 | 7 | Capítulo 2 |
| CP3 | 15 | Capítulo 3, técnica escolhida e Canvas v2 |
| CP4 | 26 | Capítulo 4 e Canvas v3 |
| CP5 | 32 | Capítulos 5 e 6 |
| Entrega final | 35 | Relatório, Canvas v4, notebook, vídeo e Dream Shaper |
| Devolutiva | 36 | Registro da devolutiva e avaliação entre pares |

As entregas vencem no início da aula indicada. O CP1 pode ser entregue até três dias depois da aula 4, porque é construído na oficina. Os documentos da aula 36 vencem no fim dela. Os detalhes estão em `checkpoints.md`.

## 5. Etapas do projeto

### Etapa 1 – Entendimento do negócio (aulas 1 a 4)

**Pergunta de controle:** que decisão vai mudar?

- Apresente o contexto e o problema real.
- Justifique por que ele importa e para quem.
- Descreva a situação atual: como a decisão é tomada hoje, quais recursos existem e que benefício se espera.
- Identifique os stakeholders e o beneficiário externo.
- Defina o objetivo de negócio e traduza-o em objetivo analítico.
- Escreva a pergunta de negócio e de duas a quatro hipóteses.
- Defina o critério de sucesso do **negócio** e o da **análise**.
- Preencha a verificação de dados pessoais.

**Entrega:** relatório de entendimento do negócio.

### Etapa 2 – Entendimento dos dados (aulas 5 a 7)

**Pergunta de controle:** os dados respondem à pergunta?

- Liste as fontes, com link, data de coleta e licença ou autorização.
- Descreva a base: linhas, colunas, período e unidade de análise.
- Monte o dicionário de dados.
- Explore: frequências para variáveis qualitativas; média, mediana, desvio, mínimo e máximo para as quantitativas.
- Use histograma, boxplot e dispersão quando ajudarem.
- Registre problemas de qualidade: ausentes, duplicatas, inconsistências e valores implausíveis.
- Diga o que a exploração mostrou sobre as hipóteses.

**Entrega:** relatório de entendimento dos dados.

### Etapa 3 – Preparação dos dados (aulas 8 a 15)

**Pergunta de controle:** a base está pronta e sem vazamento de dados?

- Selecione linhas e colunas e justifique as exclusões.
- Trate valores ausentes e extremos. Explique o motivo; não apague por hábito.
- Crie variáveis derivadas e codifique as categóricas, quando necessário.
- Junte bases e confira se a junção preservou os registros.
- Padronize ou normalize, se a técnica exigir.
- **Separe treino e teste antes** de calcular médias, escalas ou preenchimentos.
- Registre cada transformação em ordem.

**Entrega:** base preparada, registro das transformações e modelo de referência. Projetos não supervisionados entregam um perfil descritivo no lugar do modelo de referência.

### Etapa 4 – Modelagem (aulas 16 a 26)

**Pergunta de controle:** a técnica é adequada ao problema?

- Justifique a técnica pelo problema e pelos dados.
- Descreva como o modelo será testado (seção 6).
- Registre os parâmetros de cada tentativa.
- Compare ao menos duas opções: duas técnicas, ou uma técnica e uma referência simples.
- Verifique se os resultados fazem sentido para o negócio.

**Entrega:** modelos, parâmetros e justificativas.

### Etapa 5 – Avaliação (aulas 27 a 32)

**Pergunta de controle:** o critério de sucesso foi atingido?

- Compare o resultado com os critérios definidos na etapa 1.
- Traduza os erros do modelo em consequências para o negócio.
- Aponte limitações e riscos, inclusive éticos.
- Revise o processo: o que funcionou, o que falhou e o que o grupo faria diferente.
- Decida: implementar, refinar ou não usar. **"Não usar" é uma conclusão válida**, se for bem justificada.

**Entrega:** relatório de avaliação e recomendações.

### Etapa 6 – Implementação (aulas 31 a 36)

**Pergunta de controle:** quem usa, quando e com qual cuidado?

- Recomende ações concretas, com responsável, prazo e custo estimado.
- Explique como o resultado entraria na rotina da organização.
- Defina como monitorar o modelo e quando revisá-lo.
- Indique os próximos passos.
- Apresente o resultado ao beneficiário em linguagem simples.

**Entrega:** plano de implementação, apresentação final, vídeo e devolutiva.

## 6. Como escolher e avaliar a técnica

| O que você quer | Tipo | Técnicas | Como mostrar que funciona |
|---|---|---|---|
| Estimar um valor | Regressão | Linear múltipla, Ridge, Lasso | Erro no teste, comparado com prever a média |
| Prever o futuro de uma série | Séries temporais | Suavização, ARIMA, SARIMA | Validação temporal, comparada com a previsão ingênua |
| Prever uma categoria | Classificação | Logística, KNN, árvore, Random Forest | Matriz de confusão, precisão, recall e custo dos erros |
| Descobrir perfis | Agrupamento | K-Means, hierárquica, DBSCAN | Silhueta, estabilidade e utilidade dos grupos |
| Resumir muitas variáveis | Redução de dimensão | PCA | Variância explicada e significado dos componentes |
| Achar casos estranhos | Anomalias | Z-score, IQR, Isolation Forest, LOF | Revisão de casos e volume de alertas viável |
| Achar combinações | Associação | Apriori | Suporte, confiança, lift e ação possível |

Sua técnica só aparece mais tarde no curso? Peça o laboratório e o notebook com antecedência.

## 7. Onde buscar dados

| Fonte | O que oferece |
|---|---|
| [Dados Abertos de Fortaleza](https://dados.fortaleza.ce.gov.br/) | Dados municipais: economia, transporte, saúde, educação |
| [Dados Abertos do Ceará](https://dados.ceara.gov.br/) | Dados estaduais |
| [IPECE](https://www.ipece.ce.gov.br/) | Indicadores do estado e dos municípios |
| [IBGE](https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html) | Censo, PIB municipal e outras pesquisas |
| [Banco Central – SGS](https://www3.bcb.gov.br/sgspub/) | Séries econômicas |
| [SEFAZ-CE](https://www.sefaz.ce.gov.br/dados-abertos/) | Arrecadação e indicadores fiscais |
| [Fecomércio-CE – pesquisas do IPDC](https://www.fecomercio-ce.com.br/pesquisas-ipdc/) | Pesquisas sobre o comércio |
| [B3](https://www.b3.com.br/pt_br/) | Empresas listadas |

**Antes de escolher a base, confira:** ela tem relação com o Ceará? Tem registros suficientes? Está atualizada? O alvo existe nos dados? O uso é permitido?

## 8. Ética, privacidade e autoria

- **Dados pessoais:** use só o necessário. Retire nome, CPF, telefone, endereço e e-mail antes de analisar.
- **Dados de empresas:** obtenha autorização por escrito e combine o que pode ser divulgado.
- **Vídeo, Dream Shaper e notebook público:** nunca mostre dados que identifiquem pessoas.
- **IA generativa:** permitida para tirar dúvidas, revisar texto e depurar código. Declare o uso no relatório e saiba explicar tudo o que entregou. Não envie dados pessoais ou sigilosos a essas ferramentas.
- **Autoria:** cite as fontes de textos, códigos e dados. Dados inventados ou alterados para melhorar o resultado são falta grave.

## 9. Vídeo (5 a 8 minutos)

| Parte | Tempo sugerido |
|---|---:|
| Problema e decisão apoiada | 1 min |
| Dados e preparação | 1 min |
| Demonstração na tela: notebook, painel ou modelo | 2 a 3 min |
| Resultados e o que significam | 1 a 2 min |
| Recomendação e limites | 1 min |

Todos os integrantes participam da produção. O roteiro para preencher está no arquivo de formulários.

## 10. Avaliação

| Componente | Peso |
|---|---:|
| Relatório técnico + Machine Learning Canvas | 60% |
| Vídeo de apresentação | 30% |
| Participação e engajamento | 10% |

Os critérios e níveis estão em `rubrica_avaliacao.md`. Leia a rubrica **antes** de começar.

## 11. Modelos para preencher

| Arquivo | Uso |
|---|---|
| `modelo_relatorio.docx` | Relatório, um capítulo por checkpoint |
| `modelo_canvas.docx` | Canvas, versões 1 a 4 |
| `modelo_formularios.docx` | Dados pessoais, autorização, vídeo, devolutiva e avaliação entre pares |

## 12. Referências de apoio

- CHAPMAN, Pete et al. **CRISP-DM 1.0**: step-by-step data mining guide. SPSS, 2000.
- [Guia do CRISP-DM da IBM](https://www.ibm.com/docs/pt-br/SS3RA7_18.5.0/nl/pt/BR/pdf/ModelerCRISPDM.pdf), em português.
- DORARD, Louis. [Machine Learning Canvas](https://www.ownml.co/machine-learning-canvas).
- Lista completa em `referencias/bibliografia.md`.
