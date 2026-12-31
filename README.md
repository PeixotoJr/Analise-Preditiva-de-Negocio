# Análise Preditiva de Negócios

**Do problema à decisão: formular, modelar, avaliar e implementar.**

Material da disciplina G504 da Universidade de Fortaleza (UNIFOR), do Prof. Me. Júlio Peixoto: 72 horas, 36 aulas em 18 encontros.

> **Como transformar dados em modelos preditivos capazes de resolver problemas reais de negócios?**

Não é preciso saber programar para começar.

> **Os dados são sintéticos.** A Rede Aroeira é uma empresa fictícia, e todas as bases foram criadas para as aulas. Não use os resultados como fatos sobre o mercado.

## Como usar

- **Slides:** abra o PDF do encontro na tabela abaixo.
- **Laboratórios:** baixe o arquivo HTML e abra no navegador. Funciona sem internet e no celular.
- **Notebooks:** abra o arquivo e clique em **Abrir no Colab**. Sem o botão, baixe o `.ipynb`, envie-o ao [Google Colab](https://colab.research.google.com/) e, se ele pedir a base, envie o CSV de `datasets/`.
- **Listas:** questões discursivas, no estilo do ENADE. Escreva a resposta e só depois abra o padrão de resposta.
- **Dúvidas comuns:** [perguntas frequentes](docs/faq.md).

## Encontros

<!-- encontros:inicio -->
| Encontro | Aulas | Tema | Slides | Laboratórios | Notebooks | Projeto |
|---:|---|---|---|---|---|---|
| 1 | 1 e 2 | Do Problema à Previsão | [PDF](unidades/unidade_01_crisp_dm/slides/encontro01_decisao_fundamentos.pdf) | [U1-A](unidades/unidade_01_crisp_dm/laboratorios/lab_u1a_decidir_com_previsao.html) | [N02](unidades/unidade_01_crisp_dm/notebooks/N02_primeiro_contato.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_01_crisp_dm/notebooks/N02_primeiro_contato.ipynb)) | – |
| 2 | 3 e 4 | CRISP-DM e Formulação | [PDF](unidades/unidade_01_crisp_dm/slides/encontro02_crisp_dm.pdf) | [U1-B](unidades/unidade_01_crisp_dm/laboratorios/lab_u1b_crisp_dm_pergunta.html) | [N04](unidades/unidade_01_crisp_dm/notebooks/N04_os_dados_existem.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_01_crisp_dm/notebooks/N04_os_dados_existem.ipynb)) | CP1 (aula 4) |
| 3 | 5 e 6 | Preparação e Regressão | [PDF](unidades/unidade_02_modelagem_supervisionada/slides/encontro03_preparacao_regressao.pdf) | [H01](unidades/unidade_02_modelagem_supervisionada/laboratorios/h01_reta_residuos_erros.html) | [N05](unidades/unidade_02_modelagem_supervisionada/notebooks/N05_preparacao_reta.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N05_preparacao_reta.ipynb)), [N06](unidades/unidade_02_modelagem_supervisionada/notebooks/N06_regressao_multipla.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N06_regressao_multipla.ipynb)) | – |
| 4 | 7 e 8 | Diagnóstico e Séries | [PDF](unidades/unidade_02_modelagem_supervisionada/slides/encontro04_diagnostico_series.pdf) | [H02](unidades/unidade_02_modelagem_supervisionada/laboratorios/h02_diagnostico_multicolinearidade.html), [H03](unidades/unidade_02_modelagem_supervisionada/laboratorios/h03_componentes_serie.html) | [N07](unidades/unidade_02_modelagem_supervisionada/notebooks/N07_diagnostico_vif_ridge.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N07_diagnostico_vif_ridge.ipynb)), [N08](unidades/unidade_02_modelagem_supervisionada/notebooks/N08_componentes_acf.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N08_componentes_acf.ipynb)) | CP2 (aula 7) |
| 5 | 9 e 10 | Previsão de Séries | [PDF](unidades/unidade_02_modelagem_supervisionada/slides/encontro05_previsao_series.pdf) | [H04](unidades/unidade_02_modelagem_supervisionada/laboratorios/h04_suavizacao_validacao.html), [H05](unidades/unidade_02_modelagem_supervisionada/laboratorios/h05_arima_sarima.html) | [N09](unidades/unidade_02_modelagem_supervisionada/notebooks/N09_suavizacao_validacao.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N09_suavizacao_validacao.ipynb)), [N10](unidades/unidade_02_modelagem_supervisionada/notebooks/N10_arima_sarima_prophet.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N10_arima_sarima_prophet.ipynb)) | – |
| 6 | 11 e 12 | Classificação | [PDF](unidades/unidade_02_modelagem_supervisionada/slides/encontro06_classificacao.pdf) | [H06](unidades/unidade_02_modelagem_supervisionada/laboratorios/h06_limiar_matriz_roc.html), [H07](unidades/unidade_02_modelagem_supervisionada/laboratorios/h07_knn_arvore.html) | [N11](unidades/unidade_02_modelagem_supervisionada/notebooks/N11_logistica_limiar.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N11_logistica_limiar.ipynb)), [N12](unidades/unidade_02_modelagem_supervisionada/notebooks/N12_knn_arvore_classificadores.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N12_knn_arvore_classificadores.ipynb)) | – |
| 7 | 13 e 14 | Comparação e Sobreajuste | [PDF](unidades/unidade_02_modelagem_supervisionada/slides/encontro07_floresta_sobreajuste.pdf) | [H06](unidades/unidade_02_modelagem_supervisionada/laboratorios/h06_limiar_matriz_roc.html), [H08](unidades/unidade_02_modelagem_supervisionada/laboratorios/h08_sobreajuste_validacao.html) | [N13](unidades/unidade_02_modelagem_supervisionada/notebooks/N13_comparacao_classificadores.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N13_comparacao_classificadores.ipynb)), [N14](unidades/unidade_02_modelagem_supervisionada/notebooks/N14_sobreajuste_validacao.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N14_sobreajuste_validacao.ipynb)) | – |
| 8 | 15 e 16 | Seleção e Similaridade | [PDF](unidades/unidade_02_modelagem_supervisionada/slides/encontro08_selecao_similaridade.pdf) | [H06](unidades/unidade_02_modelagem_supervisionada/laboratorios/h06_limiar_matriz_roc.html), [H08](unidades/unidade_02_modelagem_supervisionada/laboratorios/h08_sobreajuste_validacao.html), [H09](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h09_distancias_escala.html) | [N15](unidades/unidade_02_modelagem_supervisionada/notebooks/N15_busca_custo.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_02_modelagem_supervisionada/notebooks/N15_busca_custo.ipynb)), [N16](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N16_distancias_vizinhos.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N16_distancias_vizinhos.ipynb)) | CP3 (aula 15) |
| 9 | 17 e 18 | Escala e K-Means | [PDF](unidades/unidade_03_aprendizado_nao_supervisionado/slides/encontro09_escala_kmeans.pdf) | [H09](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h09_distancias_escala.html), [H10](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h10_kmeans_escolha_k.html) | [N17](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N17_escala_cosseno_jaccard.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N17_escala_cosseno_jaccard.ipynb)), [N18](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N18_kmeans.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N18_kmeans.ipynb)) | – |
| 10 | 19 e 20 | Quantos Grupos? | [PDF](unidades/unidade_03_aprendizado_nao_supervisionado/slides/encontro10_quantos_grupos_hierarquica.pdf) | [H10](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h10_kmeans_escolha_k.html), [H11](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h11_hierarquica_dbscan.html) | [N19](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N19_escolha_k.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N19_escolha_k.ipynb)), [N20](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N20_dendrograma.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N20_dendrograma.ipynb)) | – |
| 11 | 21 e 22 | DBSCAN e PCA | [PDF](unidades/unidade_03_aprendizado_nao_supervisionado/slides/encontro11_dbscan_pca.pdf) | [H11](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h11_hierarquica_dbscan.html), [H12](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h12_pca.html) | [N21](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N21_dbscan_perfis.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N21_dbscan_perfis.ipynb)), [N22](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N22_pca_variancia.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N22_pca_variancia.ipynb)) | – |
| 12 | 23 e 24 | PCA na Prática e Anomalias | [PDF](unidades/unidade_03_aprendizado_nao_supervisionado/slides/encontro12_pca_anomalias.pdf) | [H12](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h12_pca.html), [H13](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h13_anomalias.html) | [N23](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N23_pca_interpretacao.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N23_pca_interpretacao.ipynb)), [N24](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N24_zscore_iqr_contexto.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N24_zscore_iqr_contexto.ipynb)) | – |
| 13 | 25 e 26 | Fraudes e Cestas | [PDF](unidades/unidade_03_aprendizado_nao_supervisionado/slides/encontro13_anomalias_associacao.pdf) | [H13](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h13_anomalias.html), [H14](unidades/unidade_03_aprendizado_nao_supervisionado/laboratorios/h14_associacao.html) | [N25](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N25_isolation_forest_lof.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N25_isolation_forest_lof.ipynb)), [N26](unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N26_apriori.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_03_aprendizado_nao_supervisionado/notebooks/N26_apriori.ipynb)) | CP4 (aula 26) |
| 14 | 27 e 28 | Estratégia e Valor da Decisão | [PDF](unidades/unidade_04_estrategia_implementacao/slides/encontro14_estrategia_valor.pdf) | [H06](unidades/unidade_02_modelagem_supervisionada/laboratorios/h06_limiar_matriz_roc.html) | [N28](unidades/unidade_04_estrategia_implementacao/notebooks/N28_valor_esperado.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_04_estrategia_implementacao/notebooks/N28_valor_esperado.ipynb)) | – |
| 15 | 29 e 30 | Comunicação e Painéis | [PDF](unidades/unidade_04_estrategia_implementacao/slides/encontro15_comunicacao_paineis.pdf) | – | – | – |
| 16 | 31 e 32 | Implementação e Monitoramento | [PDF](unidades/unidade_04_estrategia_implementacao/slides/encontro16_implementacao_monitoramento.pdf) | [H15](unidades/unidade_04_estrategia_implementacao/laboratorios/h15_monitoramento.html) | [N31](unidades/unidade_04_estrategia_implementacao/notebooks/N31_modelo_em_uso.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_04_estrategia_implementacao/notebooks/N31_modelo_em_uso.ipynb)), [N32](unidades/unidade_04_estrategia_implementacao/notebooks/N32_monitoramento.ipynb) ([Colab](https://colab.research.google.com/github/PeixotoJr/Analise-Preditiva-de-Negocio/blob/main/unidades/unidade_04_estrategia_implementacao/notebooks/N32_monitoramento.ipynb)) | CP5 (aula 32) |
| 17 | 33 e 34 | Ética e Consolidação | [PDF](unidades/unidade_04_estrategia_implementacao/slides/encontro17_etica_consolidacao.pdf) | [H16](unidades/unidade_04_estrategia_implementacao/laboratorios/h16_justica_grupos.html) | – | – |
| 18 | 35 e 36 | Apresentações e Síntese | [PDF](unidades/unidade_04_estrategia_implementacao/slides/encontro18_apresentacoes_sintese.pdf) | – | – | Entrega final (aula 35), Devolutiva (aula 36) |
<!-- encontros:fim -->

## As quatro unidades

| Unidade | Aulas | Horas | Conteúdo |
|---|---|---:|---|
| I | 1 a 4 | 8 | Problemas de negócio, fundamentos e CRISP-DM |
| II | 5 a 15 | 22 | Regressão, séries temporais, classificação e seleção de modelos |
| III | 16 a 26 | 22 | Distâncias, agrupamento, PCA, anomalias e associação |
| IV | 27 a 36 | 20 | Estratégia, comunicação, implementação, monitoramento e ética |

## Listas de exercícios

Uma por unidade, sem nota, com contas à mão, leitura de resultados e decisões de negócio.

- [Lista I – Problema de negócio e CRISP-DM](listas/lista_01_problema_crisp_dm.md)
- [Lista II – Regressão, séries temporais e classificação](listas/lista_02_modelagem_supervisionada.md)
- [Lista III – Grupos, componentes, anomalias e associação](listas/lista_03_nao_supervisionado.md)
- [Lista IV – Do modelo à decisão](listas/lista_04_estrategia_implementacao.md)

## Avaliação

A nota é única (AV3) e vem da **Atividade Vivencial**: um projeto em grupo, com um problema real e um beneficiário de fora da universidade. Os exercícios são formativos, e as respostas estão no próprio material.

- [Roteiro do projeto](atividade_vivencial/roteiro_otimizado.md)
- [Checkpoints](atividade_vivencial/checkpoints.md)
- [Rubrica](atividade_vivencial/rubrica_avaliacao.md)
- [Machine Learning Canvas](atividade_vivencial/machine_learning_canvas.md)
- [Modelos em Word](atividade_vivencial/modelos_entrega/)

## Planejamento e documentação

- [Plano da disciplina](planejamento/plano_disciplina.md), [cronograma](planejamento/cronograma_36_aulas.md), [matriz](planejamento/matriz_rastreabilidade.md) e [metodologia](planejamento/metodologia_pedagogica.md)
- [Dicionário de dados](docs/dicionario-de-dados.md), [notação](docs/notacao.md) e [convenções de cálculo](docs/convencoes-de-calculo.md)
- [Bibliografia](referencias/bibliografia.md)

O **portal da disciplina** reúne tudo isso em páginas, uma por encontro. Ainda não está no ar. Para ver no seu computador, rode `python site/gera_site.py` e abra `_site/index.html`.

## Usar no computador

Requer Python 3.12 ou mais novo. O material foi testado com o 3.13.

```bash
pip install -r requirements.txt
```

Abra o notebook no Jupyter ou no VS Code. Copie a base da pasta `datasets/` para a pasta do notebook.

## Manter o material

```bash
pip install -r requirements-dev.txt
python scripts/refaz_tudo.py             # refaz bases, laboratórios e notebooks
pytest -m "not lento" -n auto            # confere números, notebooks, laboratórios e listas
```

O passo a passo, com a compilação dos slides, está em [como refazer o material](docs/como-refazer.md). Para pôr no ar, siga [publicar no GitHub](docs/publicar.md). Para propor uma mudança, leia [como contribuir](CONTRIBUTING.md) e o [código de conduta](CODE_OF_CONDUCT.md).

## Licença e direitos

O **código** segue a licença [MIT](licencas/MIT.txt). O **conteúdo** segue a [CC BY-NC-SA 4.0](licencas/CC-BY-NC-SA-4.0.txt): pode ser copiado e adaptado com crédito, sem uso comercial e com a mesma licença. O Machine Learning Canvas adaptado segue a CC BY-SA 4.0. A marca e o template da UNIFOR não estão incluídos. Veja [LICENSE.md](LICENSE.md).

Para citar este material, use o arquivo [CITATION.cff](CITATION.cff).
