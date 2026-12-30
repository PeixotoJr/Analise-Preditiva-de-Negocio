# Metodologia pedagógica

## 1. Princípio

O curso combina **aprendizagem baseada em projetos** com aulas curtas e prática guiada. Toda técnica segue o mesmo caminho:

**Problema de negócio → Entendimento dos dados → Preparação → Modelagem → Avaliação → Interpretação → Decisão**

Três regras valem para todas as aulas:

1. A aula começa por uma decisão de negócio, nunca pela fórmula.
2. Toda equação vem com um exemplo numérico e uma frase de interpretação.
3. A aula termina com "o que isso muda no meu projeto?".

## 2. Estrutura da aula

| Bloco | Etapa | Duração |
|---|---|---:|
| Teoria (60 min) | Contextualização e problema de negócio | 10 min |
| | Fundamentação conceitual | 25 min |
| | Demonstração e interpretação | 25 min |
| Prática (60 min) | Laboratório | 40 min |
| | Discussão dos resultados | 15 min |
| | Síntese e conexão com o projeto | 5 min |

As aulas 4, 34, 35 e 36 usam outra divisão, sempre com 60 + 60 min. Nas duas últimas, a parte teórica é a defesa e a discussão conceitual dos projetos.

## 3. CRISP-DM como fio condutor

As aulas não seguem as fases em linha reta, porque os alunos precisam aprender as técnicas antes de escolher uma. Há **duas trilhas em paralelo**: a de técnicas, em sala, e a do projeto, por checkpoints.

| Fase | Quando o grupo trabalha nela | O que a aula oferece | Pergunta de controle | Marco |
|---|---|---|---|---|
| Entendimento do negócio | Aulas 1 a 4 | Formulação do problema e Canvas | Que decisão vai mudar? | CP1 |
| Entendimento dos dados | Aulas 5 a 7 | Exploração, qualidade e diagnóstico | Os dados respondem à pergunta? | CP2 |
| Preparação dos dados | Aulas 8 a 15 | Limpeza, codificação, escala e validação | A base está pronta e sem vazamento? | CP3 |
| Modelagem | Aulas 16 a 26 | Técnicas não supervisionadas e refinamento | A técnica é adequada ao problema? | CP4 |
| Avaliação | Aulas 27 a 32 | Custo do erro, comunicação e indicadores | O critério de sucesso foi atingido? | CP5 |
| Implementação | Aulas 31 a 36 | Uso, monitoramento, ética e devolutiva | Quem usa, quando e com qual cuidado? | Final |

**Voltar uma fase é esperado.** Cada checkpoint pede que o grupo registre o que mudou em relação ao anterior e por quê.

## 4. Como cada grupo escolhe a técnica

| O negócio quer… | Tipo de problema | Técnicas | Aulas |
|---|---|---|---|
| Estimar um valor | Regressão | Linear múltipla, Ridge, Lasso | 5 a 7, 14 |
| Prever o futuro de uma série | Séries temporais | Suavização, SARIMA | 8 a 10 |
| Prever uma categoria | Classificação | Logística, KNN, árvore, Random Forest | 11 a 13 |
| Descobrir perfis | Agrupamento | K-Means, hierárquica, DBSCAN | 16 a 21 |
| Resumir muitas variáveis | Redução de dimensão | PCA | 22 e 23 |
| Achar casos estranhos | Anomalias | Z-score, IQR, Isolation Forest, LOF | 24 e 25 |
| Achar combinações | Associação | Apriori | 26 |

Nenhum grupo é obrigado a usar todas as técnicas. Quem precisar de uma técnica antes da aula correspondente recebe o HTML e o notebook com antecedência.

## 5. Três materiais, um só conteúdo

| Material | Papel | Pergunta que responde |
|---|---|---|
| **Beamer** | Conceito, fórmula e raciocínio | Por que funciona? |
| **HTML** | Exploração visual, sem código | O que acontece se eu mudar isto? |
| **Python** | Aplicação com dados | Como faço com os meus dados? |

Os três usam o **mesmo problema, os mesmos dados e a mesma notação**. O resultado dos laboratórios H01 a H16 é conferido com o do Python por `scripts/confere_laboratorios.py`.

**São 18 laboratórios HTML e 27 notebooks.** Os laboratórios são H01 a H16 e dois da Unidade I: U1-A e U1-B. Além de um notebook por aula nas Unidades II e III, há cinco:

| Notebook | Por que foi incluído |
|---|---|
| N02 | Primeiro contato com o Colab, para quem nunca programou |
| N04 | Conferir a base do grupo para o CP1, em casa |
| N28 | Custo do erro e limiar de decisão |
| N31 | Salvar um modelo e aplicá-lo a dados novos |
| N32 | Simular a perda de qualidade de um modelo |

## 6. Apoio a quem tem pouca experiência em Python

- Notebooks com código pronto e poucos pontos de edição, marcados com **"Altere aqui"**.
- Três níveis: executar, modificar e desafio.
- Trabalho em dupla, com troca de quem digita.
- A avaliação cobra **interpretação**, não memorização de comandos.

## 7. Cuidados recorrentes

| Erro comum | Onde é tratado |
|---|---|
| Vazamento de dados | Aulas 2, 5, 7, 13 e 14 |
| Confundir associação com causa | Aulas 2, 5 e 26 |
| Embaralhar série temporal | Aula 9 |
| Confiar só na acurácia | Aulas 13 e 15 |
| Agrupar sem padronizar | Aulas 17 e 18 |
| Escolher pela métrica e ignorar o custo | Aulas 15 e 28 |
| Usar dados pessoais sem necessidade | Aulas 4 e 33 |

## 8. Uso de IA generativa 

Permitido para tirar dúvidas, revisar texto e depurar código. O grupo declara no relatório o que usou e deve saber explicar tudo o que entregou. Não é permitido inserir dados pessoais ou sigilosos do parceiro nessas ferramentas. O texto da regra está em `atividade_vivencial/roteiro_otimizado.md`.
