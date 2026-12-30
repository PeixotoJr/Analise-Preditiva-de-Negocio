# Machine Learning Canvas

O Canvas resume o projeto em **uma página** e muda junto com ele. Não é um formulário de início de semestre.

**Como usar:** escreva frases curtas; use uma cor ou a marca "[novo]" para mostrar o que mudou; guarde todas as versões.

## 1. Os 13 blocos

| # | Bloco | Pergunta que orienta |
|---:|---|---|
| 1 | Problema de negócio | Que decisão é difícil hoje e quanto isso custa? |
| 2 | Objetivo analítico | O que o modelo vai prever, agrupar ou detectar? |
| 3 | Unidade de análise | O que é uma linha da base? Cliente, loja, mês? |
| 4 | Variáveis disponíveis | Que informações existem **antes** da decisão? |
| 5 | Variável-alvo | O que será previsto? Escreva "não se aplica" se não houver |
| 6 | Fontes de dados | De onde vêm, de que período, com que permissão? |
| 7 | Tipo de aprendizado | Supervisionado ou não supervisionado? Por quê? |
| 8 | Abordagem metodológica | Qual técnica e qual referência simples de comparação? |
| 9 | Métricas | Como o erro ou a qualidade será medido? |
| 10 | Critérios de sucesso | Que resultado faria a organização usar a solução? |
| 11 | Resultados | O que foi encontrado, em números e em uma frase? |
| 12 | Aplicação no negócio | Quem usa, quando, como e a que custo? Quem são os stakeholders? |
| 13 | Limitações e riscos | Onde o modelo falha? Que risco ético existe? Como monitorar? |

## 2. Evolução

| Blocos | v1 – CP1 | v2 – CP3 | v3 – CP4 | v4 – final |
|---|:-:|:-:|:-:|:-:|
| 1 e 2 | Preencher | Revisar | Revisar | Final |
| 3 a 6 | Rascunho | Preencher | Revisar | Final |
| 7 e 8 | Hipótese | Preencher | Revisar | Final |
| 9 e 10 | Rascunho | Preencher | Revisar | Final |
| 11 | – | Referência | Preencher | Final |
| 12 | Rascunho | – | Rascunho | Final |
| 13 | Dados pessoais | Dados | Modelo | Final |

Abaixo do Canvas, registre em até três linhas: **o que mudou desde a versão anterior e por quê**.

## 3. Exemplo preenchido (v4)

*Rede Aroeira é uma empresa fictícia. Todos os números são ilustrativos.*

| Bloco | Conteúdo |
|---|---|
| Problema de negócio | Clientes do clube cancelam sem aviso, e a rede só reage depois |
| Objetivo analítico | Estimar a probabilidade de cancelamento no mês seguinte |
| Unidade de análise | Cliente por mês |
| Variáveis disponíveis | Tempo de clube, frequência, tíquete médio, reclamações, dias sem comprar |
| Variável-alvo | Cancelou no mês seguinte (sim ou não) |
| Fontes de dados | Cadastro e compras de 24 meses, sem identificação do cliente |
| Tipo de aprendizado | Supervisionado: há histórico de quem cancelou |
| Abordagem metodológica | Regressão logística e Random Forest, comparadas com não fazer nada e com ofertar a todos |
| Métricas | Precisão, recall e resultado financeiro no teste |
| Critérios de sucesso | Campanha com resultado líquido positivo e no máximo 120 contatos por mês |
| Resultados | Em 1.000 clientes de teste, 100 avisos e 40 dos 50 cancelamentos encontrados |
| Aplicação no negócio | Lista mensal para a equipe de relacionamento; oferta de R$ 20 por cliente avisado |
| Limitações e riscos | 6 em cada 10 avisos são alarmes falsos; revisar a cada trimestre; não usar bairro como critério |

**Conta que sustenta a decisão.** A oferta custa R$ 20, convence 30% dos clientes que cancelariam e cada cliente retido vale R$ 300.

| Estratégia | Custo | Clientes retidos | Ganho | Resultado |
|---|---:|---:|---:|---:|
| Não fazer nada | R$ 0 | 0 | R$ 0 | R$ 0 |
| Ofertar a todos os 1.000 | R$ 20.000 | 15 | R$ 4.500 | −R$ 15.500 |
| **Ofertar aos 100 avisados** | **R$ 2.000** | **12** | **R$ 3.600** | **R$ 1.600** |

**O que mudou da v3 para a v4:** a métrica principal deixou de ser a acurácia e passou a ser o resultado financeiro, porque um modelo que nunca avisa acertaria 95% e não ajudaria ninguém.

## 4. Erros comuns

- Escrever a técnica antes do problema.
- Colocar como variável algo que só se conhece depois do fato.
- Definir sucesso apenas como "acurácia alta".
- Entregar a v4 igual à v1.

## 5. Crédito

Adaptado do *Machine Learning Canvas*, versão 1.1, de Louis Dorard ([ownml.co](https://www.ownml.co/machine-learning-canvas)). O modelo usado no roteiro anterior da disciplina traz a licença [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br). **Modificações:** blocos reorganizados em 13, textos reescritos em português e controle de versões acrescentado. Esta adaptação segue a mesma licença.
