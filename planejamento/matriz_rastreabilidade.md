# Matriz de rastreabilidade

Mostra como cada aula contribui para a formação do aluno e para a Atividade Vivencial.

- **Critério de avaliação:** item da AV3 que a aula prepara (pontos em `plano_disciplina.md`, seção 5).
- **Laboratórios:** H = HTML; N = notebook Python; traço = oficina em sala.

## Unidade I – Problemas de negócios e fundamentos da análise preditiva

| Aula | Unid. | Tema | Objetivo principal | Conteúdo teórico | HTML | Python | CRISP-DM | Atividade dos alunos | Entregável | Critério de avaliação |
|---:|:-:|---|---|---|---|---|---|---|---|---|
| 1 | I | Do problema de negócio à decisão | Distinguir análises descritiva, diagnóstica, preditiva e prescritiva | Decisão, incerteza e previsão; os quatro tipos de análise; sintoma × problema | U1-A | – | Entendimento do negócio | Em grupos, listar três decisões recorrentes de um negócio cearense e dizer qual previsão ajudaria em cada uma | Lista de três decisões por grupo | Participação |
| 2 | I | Fundamentos da análise preditiva | Definir unidade de análise, alvo e variáveis explicativas | Unidade de análise, alvo, *features*; supervisionado × não supervisionado; correlação × causa; vazamento de dados; treino e teste (ideia geral) | U1-A | N02 | Entendimento do negócio | Primeiro contato com o Google Colab: abrir uma base, ver tipos, resumir e fazer um gráfico | Notebook N02 executado | Participação |
| 3 | I | CRISP-DM: o fio condutor do curso | Descrever as seis fases e suas entregas | Seis fases, tarefas e entregáveis; idas e voltas entre fases; decisões típicas; Machine Learning Canvas | U1-B | – | Todas as fases | Estudo de caso: ordenar cartões de atividades nas seis fases e localizar o erro que comprometeu o projeto | Mapa do caso nas seis fases | Clareza na apresentação do CRISP-DM |
| 4 | I | Oficina de formulação do problema | Transformar uma queixa em pergunta analítica | Pergunta de negócio × objetivo analítico; hipóteses; stakeholders; critério de sucesso; dados pessoais e LGPD | U1-B | N04 | Entendimento do negócio | Preenchimento do Canvas v1 e banca rápida entre grupos, com perguntas do professor | **CP1**: ficha do problema e Canvas v1 | Entendimento do negócio; Canvas |

## Unidade II – Modelagem multivariada e ajuste de modelos aos dados

| Aula | Unid. | Tema | Objetivo principal | Conteúdo teórico | HTML | Python | CRISP-DM | Atividade dos alunos | Entregável | Critério de avaliação |
|---:|:-:|---|---|---|---|---|---|---|---|---|
| 5 | II | Preparação dos dados e regressão simples | Explorar e limpar uma base antes de modelar | Valores ausentes, tipos e duplicatas; divisão treino/teste; mínimos quadrados; intercepto e inclinação; correlação × causa | H01 | N05 | Entendimento e preparação dos dados | Mover a reta no HTML até reduzir o erro e comparar com a solução de mínimos quadrados no Python | Notebook N05 com interpretação da inclinação | Entendimento dos dados |
| 6 | II | Regressão múltipla: coeficientes, ajuste e erros | Interpretar coeficientes mantendo as demais variáveis constantes | Efeito parcial; variáveis *dummy*; R² × R² ajustado; MAE, MSE e RMSE; erro no treino × no teste | H01 | N06 | Modelagem | Montar três modelos, comparar as métricas no teste e escolher um, com justificativa | Tabela comparativa de três modelos | Entendimento dos dados |
| 7 | II | Diagnóstico, multicolinearidade e Ridge | Diagnosticar um modelo pelos resíduos | Pressupostos; gráficos de resíduos; VIF; seleção de variáveis; ideia de penalização (Ridge); vazamento por variável derivada do alvo | H02 | N07 | Modelagem | Leitura crítica do artigo: localizar os valores t usados como coeficientes e a incoerência entre R² e R² ajustado | **CP2**: relatório de entendimento dos dados | Entendimento dos dados |
| 8 | II | Séries temporais: conceito, decomposição, ACF, PACF e estacionariedade | Identificar tendência, sazonalidade, ciclo e ruído | Decomposição aditiva × multiplicativa; ACF e PACF; estacionariedade; regressão espúria | H03 | N08 | Entendimento dos dados | Construir uma série no HTML mudando os componentes e decompor a série de vendas no Python | Gráfico de decomposição comentado | Preparação dos dados |
| 9 | II | Suavização e validação temporal | Prever com médias móveis e suavização exponencial | Média móvel; suavização simples, Holt e Holt-Winters; validação aleatória × temporal; janela deslizante e expansível; MAE, RMSE e MAPE; previsão ingênua | H04 | N09 | Modelagem e avaliação | Comparar o erro obtido com validação aleatória e com validação temporal na mesma série | Tabela de erros: ingênua × suavização | Preparação dos dados |
| 10 | II | ARIMA, SARIMA, Prophet e *backtesting* | Explicar os termos p, d, q e a parte sazonal | Diferenciação; AR e MA; ACF e PACF para escolher p e q; parte sazonal; AIC; teste do resíduo; Prophet; variáveis exógenas disponíveis no futuro; *backtesting* | H05 | N10 | Modelagem e avaliação | Ajustar SARIMA, fazer *backtesting* e decidir se ele compensa frente à suavização da aula 9 | Comparação ingênua × suavização × SARIMA | Preparação dos dados |
| 11 | II | Regressão logística, probabilidade e limiar | Interpretar a probabilidade prevista por uma logística | Função logística; chance e razão de chances; limiar; falso positivo × falso negativo; acurácia, precisão e recall | H06 | N11 | Modelagem | Mover o limiar no HTML e registrar quem ganha e quem perde em cada cenário | Matriz de confusão em dois limiares, comentada | Preparação dos dados |
| 12 | II | KNN, árvores, Naive Bayes e SVM | Explicar a classificação por vizinhança e por regras | Vizinhos e padronização; pureza e índice de Gini; profundidade e poda; fronteira de decisão; pistas independentes (Naive Bayes); margem (SVM) | H07 | N12 | Modelagem | Variar K e a profundidade no HTML; no Python, extrair três regras da árvore para o gerente | Três regras escritas em linguagem de negócio | Preparação dos dados |
| 13 | II | Random Forest, *boosting*, redes neurais, desbalanceamento, ROC e AUC | Explicar por que combinar árvores reduz a instabilidade | *Bagging* e votação; *boosting*; camadas de uma rede; importância das variáveis; pesos de classe e reamostragem só no treino; F1; ROC e AUC | H06 | N13 | Modelagem e avaliação | Comparar logística, KNN, árvore e floresta na mesma base e defender uma escolha | Quadro comparativo de quatro classificadores | Preparação dos dados |
| 14 | II | Sobreajuste e validação cruzada | Reconhecer sobreajuste e subajuste | Viés e variância; treino, validação e teste; K-Fold e versão estratificada; *pipeline* contra vazamento; Ridge × Lasso | H08 | N14 | Modelagem e avaliação | Aumentar a complexidade no HTML até o sobreajuste; no Python, escolher a penalização por validação cruzada | Curva de treino × validação comentada | Modelagem |
| 15 | II | Seleção de modelos: melhor métrica × melhor decisão | Ajustar hiperparâmetros com Grid e Random Search | Hiperparâmetros; busca em grade e aleatória; AIC × BIC; custo do erro; simplicidade e explicabilidade | H06, H08 | N15 | Modelagem e avaliação | Escolher um modelo com base em uma tabela de custos e defender a decisão em 2 minutos | **CP3**: base preparada, técnica justificada, modelo de referência e Canvas v2 | Preparação dos dados; Canvas |

## Unidade III – Similaridades, agrupamentos e técnicas de aprendizado não supervisionado

| Aula | Unid. | Tema | Objetivo principal | Conteúdo teórico | HTML | Python | CRISP-DM | Atividade dos alunos | Entregável | Critério de avaliação |
|---:|:-:|---|---|---|---|---|---|---|---|---|
| 16 | III | Similaridade e distâncias | Calcular e comparar distâncias | Similaridade × dissimilaridade; Euclidiana, Manhattan, Chebyshev e Minkowski como família | H09 | N16 | Preparação dos dados e modelagem | Mover pontos no HTML e observar quando o vizinho mais próximo muda conforme a distância | Tabela de distâncias e interpretação | Modelagem |
| 17 | III | Escala, cosseno, Jaccard e matrizes de distância | Mostrar como a escala domina a distância | Padronização (z) × normalização (0 a 1); cosseno para perfil; Jaccard para presença e ausência; matriz de distância | H09 | N17 | Preparação dos dados | Comparar a matriz de distância antes e depois de padronizar indicadores municipais | Mapa de calor das distâncias, comentado | Modelagem |
| 18 | III | K-Means | Executar o K-Means passo a passo | Atribuição e atualização; centróide; inércia; inicialização; formato dos grupos; primeira noção de silhueta | H10 | N18 | Modelagem | Acompanhar cada iteração no HTML e repetir com o Scikit-learn | Segmentação inicial com K justificado | Modelagem |
| 19 | III | Escolha de K: cotovelo e silhueta | Usar cotovelo e silhueta para escolher K | Inércia × K; coeficiente de silhueta; estabilidade com outras sementes; número de segmentos que o negócio consegue atender | H10 | N19 | Modelagem e avaliação | Defender um valor de K usando duas evidências numéricas e uma de negócio | Justificativa de K em um parágrafo | Modelagem |
| 20 | III | Clusterização hierárquica e dendrogramas | Construir e ler um dendrograma | Aglomeração; ligação simples, completa, média e Ward; altura e corte do dendrograma | H11 | N20 | Modelagem | Trocar o método de ligação e discutir como os grupos mudam | Dendrograma com corte justificado | Modelagem |
| 21 | III | DBSCAN, comparação e perfil dos segmentos | Explicar agrupamento por densidade | Raio e mínimo de pontos; núcleo, borda e ruído; HDBSCAN (complementar); perfil e nome dos segmentos | H11 | N21 | Modelagem e avaliação | Comparar K-Means e DBSCAN em dados com formatos diferentes e criar fichas dos segmentos | Fichas dos segmentos: nome, perfil e ação sugerida | Modelagem |
| 22 | III | PCA: variância, covariância e componentes | Explicar por que variáveis redundantes atrapalham | Redundância; matriz de covariância; autovetor como direção e autovalor como quantidade de variação; componentes principais | H12 | N22 | Preparação dos dados e modelagem | Girar o eixo no HTML até maximizar a variância e conferir com o componente calculado | Tabela de variância explicada | Modelagem |
| 23 | III | PCA: escolha, interpretação e uso | Escolher o número de componentes | *Scree plot*; cargas; projeção em 2D e 3D; perda de informação; PCA antes da clusterização | H12 | N23 | Modelagem e avaliação | Projetar os segmentos da aula 18 em 2D e nomear os dois eixos | Gráfico 2D com eixos nomeados | Modelagem |
| 24 | III | Anomalias: Z-score, IQR e contexto | Diferenciar erro, valor extremo e anomalia | Anomalia global × contextual; Z-score e mascaramento; IQR; decisão sobre o que fazer com o caso | H13 | N24 | Preparação dos dados e modelagem | Inserir observações no HTML e ver por que os métodos discordam | Lista de casos com decisão: manter, corrigir ou investigar | Modelagem |
| 25 | III | Isolation Forest, LOF e One-Class SVM | Explicar a intuição dos três métodos | Isolamento por cortes aleatórios; densidade local; fronteira de normalidade (complementar); taxa de contaminação; revisão humana | H13 | N25 | Modelagem e avaliação | Comparar os alertas dos métodos e montar uma fila de investigação | Fila de investigação priorizada | Modelagem |
| 26 | III | Regras de associação | Calcular suporte, confiança e lift | Transações; suporte mínimo; poda do Apriori; confiança × lift; associação não é causa | H14 | N26 | Modelagem | Filtrar regras e propor duas ações comerciais, com o risco de cada uma | **CP4**: modelos, parâmetros, justificativas e Canvas v3 | Modelagem; Canvas |

## Unidade IV – Estratégia de negócios orientada a dados e implementação de soluções analíticas

| Aula | Unid. | Tema | Objetivo principal | Conteúdo teórico | HTML | Python | CRISP-DM | Atividade dos alunos | Entregável | Critério de avaliação |
|---:|:-:|---|---|---|---|---|---|---|---|---|
| 27 | IV | Análise preditiva na estratégia do negócio | Ligar o modelo a um objetivo estratégico | Cadeia dado → modelo → decisão → resultado; indicador técnico × indicador de negócio; maturidade analítica | – | – | Avaliação | Desenhar a cadeia de decisão do projeto e confrontá-la com os critérios do CP1 | Cadeia de decisão do projeto | Avaliação |
| 28 | IV | Do modelo à decisão: custo do erro e valor esperado | Calcular o valor esperado de uma ação | Matriz de custos; valor esperado; limiar de equilíbrio; comparação com não fazer nada | H06 | N28 | Avaliação | Traçar a curva de resultado financeiro por limiar e recomendar um ponto de operação | Recomendação de limiar com impacto estimado | Avaliação |
| 29 | IV | Comunicação de resultados e recomendações | Adaptar a mensagem ao público | Contexto, achado, evidência, recomendação e risco; escolha de gráfico; incerteza em linguagem simples; título que conclui | – | – | Avaliação | Reescrever um relatório técnico em uma página executiva, com revisão entre grupos | Página executiva do projeto | Avaliação; Insights do vídeo |
| 30 | IV | *Dashboards* para gestores | Definir perguntas, indicadores e filtros de um painel | Painel orientado a decisão; hierarquia visual; indicador, meta e tendência; filtros; acessibilidade | – | – | Avaliação e implementação | Prototipar o painel do projeto na ferramenta escolhida pelo grupo | Protótipo do painel | Demonstração da solução (vídeo) |
| 31 | IV | Implementação de soluções analíticas | Descrever formas de colocar um modelo em uso | Uso em lote × em tempo real; *pipeline* salvo; responsáveis; integração; custos; piloto | – | N31 | Implementação | Salvar o modelo, aplicá-lo a dados novos e escrever o passo a passo de uso | Plano de implementação: atividade, responsável, prazo e custo | Implementação |
| 32 | IV | Monitoramento e atualização de modelos | Explicar por que modelos perdem qualidade | Mudança nos dados e na relação com o alvo; limite de alerta; frequência de revisão; registro de versões; retirada de uso | H15 | N32 | Implementação | Simular a degradação de um modelo e definir quando agir | **CP5**: relatório de avaliação e plano de implementação | Avaliação; Implementação |
| 33 | IV | Ética, privacidade e responsabilidade | Identificar riscos de privacidade e discriminação | Finalidade, necessidade e transparência; anonimização; decisões automatizadas e direito à revisão; viés nos dados; explicabilidade; uso responsável de IA generativa | H16 | – | Todas as fases | Auditar o projeto de outro grupo com uma lista de verificação ética | Lista de verificação ética preenchida | Avaliação; Implementação |
| 34 | IV | Oficina de consolidação | Verificar a coerência entre problema, dados, modelo e recomendação | Coerência do CRISP-DM de ponta a ponta; revisão por pares; roteiro de vídeo; citação de fontes e declaração de uso de IA | – | – | Todas as fases | Autoavaliação pela rubrica, revisão cruzada e ensaio do vídeo | Versão quase final do relatório e roteiro do vídeo | Todos os critérios |
| 35 | IV | Apresentações finais (AV3) | Apresentar a solução com clareza | Defesa de escolhas técnicas; limites do modelo; ligação com a decisão | – | – | Implementação | Exibição do vídeo e demonstração da solução | **Entrega final**: relatório, Canvas v4 e vídeo | Todos os critérios |
| 36 | IV | Devolutiva ao parceiro e síntese | Entregar o resultado a quem pode usá-lo | Retomada das seis fases; técnicas × problemas; lições aprendidas; continuidade | – | – | Implementação | Apresentações restantes e devolutiva aos parceiros externos | **Devolutiva**: registro da entrega ao parceiro e avaliação entre pares | Implementação; Participação |

## Visão por fase do CRISP-DM

| Fase | Aulas que tratam da fase | Checkpoint |
|---|---|---|
| Entendimento do negócio | 1, 2, 3, 4, 33, 34 | CP1 |
| Entendimento dos dados | 3, 5, 8, 33, 34 | CP2 |
| Preparação dos dados | 3, 5, 16, 17, 22, 24, 33, 34 | CP3 |
| Modelagem | 3, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 33, 34 | CP4 |
| Avaliação | 3, 9, 10, 13, 14, 15, 19, 21, 23, 25, 27, 28, 29, 30, 33, 34 | CP5 |
| Implementação | 3, 30, 31, 32, 33, 34, 35, 36 | CP5 e entrega final |

## Visão por tópico do plano de ensino

| Tópico | Conteúdo | Aulas |
|---|---|---|
| 01.01 | Identificação e formulação de problemas de negócio | 1, 4 |
| 01.02 | Importância da análise preditiva na tomada de decisão | 1 |
| 01.03 | Fundamentos da análise preditiva | 2 |
| 01.04 | Etapas do processo de modelagem preditiva | 3, 4 |
| 02.01 | Modelos de regressão multivariada | 5, 6, 7 |
| 02.02 | Modelos de séries temporais | 8, 9, 10 |
| 02.03 | Modelos de classificação | 11, 12, 13 |
| 02.04 | Avaliação e seleção de modelos | 14, 15 |
| 03.01 | Medidas de similaridade e distância | 16, 17 |
| 03.02 | Técnicas de agrupamento | 18, 19, 20, 21 |
| 03.03 | PCA e redução de dimensionalidade | 22, 23 |
| 03.04 | Detecção de anomalias e associação de padrões | 24, 25, 26 |
| 04.01 | Integração da análise preditiva na estratégia de negócios | 27, 28, 35, 36 |
| 04.02 | Comunicação de resultados e recomendações analíticas | 29, 30, 34, 35, 36 |
| 04.03 | Implementação e acompanhamento de soluções analíticas | 31, 32, 34, 35, 36 |
| 04.04 | Ética, privacidade e responsabilidade | 33, 35, 36 |

## Visão por laboratório HTML

| Código | Laboratório | Aulas |
|---|---|---|
| U1-A | Decidir com previsão | 1, 2 |
| U1-B | Do CRISP-DM à pergunta | 3, 4 |
| H01 | Regressão: reta, resíduos e erros | 5, 6 |
| H02 | Diagnóstico e multicolinearidade | 7 |
| H03 | Componentes de uma série | 8 |
| H04 | Suavização e validação temporal | 9 |
| H05 | ARIMA e SARIMA | 10 |
| H06 | Limiar, matriz de confusão e ROC | 11, 13, 15, 28 |
| H07 | KNN e árvores de decisão | 12 |
| H08 | Sobreajuste e validação cruzada | 14, 15 |
| H09 | Distâncias e escala | 16, 17 |
| H10 | K-Means e escolha de K | 18, 19 |
| H11 | Hierárquica e DBSCAN | 20, 21 |
| H12 | PCA | 22, 23 |
| H13 | Detecção de anomalias | 24, 25 |
| H14 | Regras de associação | 26 |
| H15 | Monitoramento de um modelo em uso | 32 |
| H16 | Justiça entre grupos e privacidade | 33 |
