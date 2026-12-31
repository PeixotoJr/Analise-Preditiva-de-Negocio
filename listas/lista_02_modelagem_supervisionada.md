# Lista II – Regressão, séries temporais e classificação

<!-- Montado por scripts/monta_listas.py. Não edite aqui: mude fontes_listas/. -->

**Análise Preditiva de Negócios (G504)** · Exercícios formativos, **sem nota**. São questões discursivas, no estilo do ENADE: uma situação, os dados e o que se pede.

Responda por escrito, com frases completas e os cálculos. Só depois abra o padrão de resposta. Cada questão vale 10 pontos, que servem **só para você se corrigir**.

Os dados da Rede Aroeira são sintéticos. As outras empresas são exemplos inventados.

### 1. Preencher o vazio
*Encontro 3 · aula 5 · conta à mão*

Para prever o faturamento de lojas, uma equipe separou os dados em treino e teste. O fluxo de pessoas por dia, em quatro lojas do **treino**, é 300, 340, 360 e 2.000. Uma quinta loja do treino está sem o dado, e a equipe precisa preencher o vazio.

Um dos analistas sugeriu: “vamos calcular a mediana com todas as lojas, do treino e do teste. Quanto mais dados, melhor”.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule a média e a mediana do fluxo das quatro lojas do treino. (valor: 3,0 pontos)

b) Escolha o valor que a equipe deve usar e justifique. (valor: 3,0 pontos)

c) Avalie a sugestão do analista. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Média: 750. Mediana: 350.

b) A **mediana**. A média foi puxada pelo 2.000, e nenhuma loja comum tem perto de 750 pessoas por dia. Vale também verificar se o 2.000 está certo.

c) A sugestão causa **vazamento de dados**. O teste faz o papel do futuro, e o futuro não pode ajudar a preencher o passado. A mediana deve ser calculada só no treino e depois usada nos dois conjuntos. Neste caso, mais dados não é melhor: a nota do teste deixaria de ser confiável.

**Para se corrigir:** no item c, dizer que “está errado” sem explicar o papel do teste vale 1 ponto.

</details>

### 2. A reta do açaí
*Encontro 3 · aula 5 · conta à mão*

Uma loja de açaí em Sobral anotou, por quatro semanas, o gasto com anúncios e as vendas.

| Anúncios (centenas de R$) | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Vendas (R$ mil) | 10 | 13 | 15 | 18 |

A dona quer usar uma reta para decidir o orçamento de anúncios. Ela pensa em gastar R$ 2.000 em uma única semana, o que corresponde a 20 na escala do quadro.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule a inclinação e o intercepto da reta de regressão e interprete a inclinação para a dona da loja. (valor: 4,0 pontos)

b) Calcule e interprete o resíduo da terceira semana. (valor: 2,0 pontos)

c) Preveja as vendas para 5 e para 20 centenas de reais em anúncios e discuta se as duas previsões merecem a mesma confiança. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) As médias são 2,5 e 14. Inclinação: 13 ÷ 5 = **2,6**. Intercepto: 14 − 2,6 × 2,5 = **7,5**. Nesses dados, cada R$ 100 a mais em anúncios está associado a R$ 2,6 mil a mais em vendas.

b) A reta prevê 15,3. O resíduo é 15 − 15,3 = **−0,3**: a loja vendeu R$ 300 a menos que o esperado pela reta.

c) Com 5: **20,5**. Com 20: **59,5**. Não merecem a mesma confiança. O 5 está logo depois do que foi observado, de 1 a 4. O 20 está muito longe, e nada garante que a reta continue: o efeito dos anúncios pode se esgotar. Além disso, são só quatro semanas.

**Para se corrigir:** no item a, vale 1,5 ponto por coeficiente e 1 pela interpretação. Escrever que o anúncio **causa** o aumento, sem ressalva, tira meio ponto.

</details>

### 3. Lendo quatro coeficientes
*Encontros 3 e 4 · aulas 6 e 7 · leitura de resultado*

A Rede Aroeira ajustou uma regressão múltipla para o faturamento mensal das lojas, em R$ mil:

faturamento = 34,5 + 5,135 × divulgação + 0,096 × fluxo + 0,263 × área + 44,924 × shopping

A divulgação está em R$ mil, o fluxo em pessoas por dia e a área em m². A variável shopping vale 1 para loja de shopping e 0 para loja de rua.

Um diretor pediu para incluir também o **número de vagas** do estacionamento. Quando se prevê o número de vagas usando só as outras variáveis, o R² é 0,96.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule o faturamento esperado de uma loja de shopping com R$ 8 mil de divulgação, 500 pessoas por dia e 150 m². (valor: 3,0 pontos)

b) Interprete o coeficiente da área para uma ampliação de 20 m². (valor: 3,0 pontos)

c) Calcule o fator de inflação da variância (VIF) do número de vagas e recomende, com justificativa, se a variável deve entrar no modelo. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) 34,5 + 41,1 + 48,0 + 39,5 + 44,9 = **R$ 208 mil**.

b) 20 m² a mais estão associados a R$ 5,3 mil a mais de faturamento por mês, **mantendo as outras variáveis iguais**. Isso não garante que ampliar uma loja aumente a venda nesse valor.

c) VIF = 1 ÷ (1 − 0,96) = **25**, muito acima de 10, limite de alerta comum. As vagas repetem o que outras variáveis, como a área, já contam. Recomenda-se **não** incluir: o modelo quase não ganha, e os coeficientes ficam instáveis e difíceis de interpretar.

**Para se corrigir:** no item b, a frase sem “mantendo as outras variáveis iguais” vale metade. No item c, vale 2 pontos pela conta e 2 pela recomendação justificada.

</details>

### 4. Dezembro foi mesmo melhor que julho?
*Encontro 4 · aula 8 · leitura de resultado*

O diretor comercial da Rede Aroeira quer premiar a equipe pelo “salto de dezembro”. Os dados de 2026 são:

| Mês | Vendas (R$ mil) | Índice sazonal |
|---|---:|---:|
| Julho | 795,7 | 1,07 |
| Dezembro | 974,3 | 1,29 |

O índice sazonal mostra quanto o mês costuma ficar acima ou abaixo de um mês médio. Um índice de 1,10, por exemplo, indica um mês 10% mais forte.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule, em porcentagem, quanto dezembro vendeu a mais que julho. (valor: 2,0 pontos)

b) Retire o efeito da estação dos dois meses e compare-os de novo. Apresente os cálculos. (valor: 4,0 pontos)

c) Com base nos itens anteriores, argumente a favor ou contra o prêmio e sugira uma forma mais justa de avaliar a equipe. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) **22%** a mais.

b) Julho: 795,7 ÷ 1,07 = **744**. Dezembro: 974,3 ÷ 1,29 = **755**. A diferença cai para **1,6%**.

c) O argumento mais forte é **contra**: quase todo o salto é o calendário, porque dezembro sempre vende mais. Para premiar, compare com dezembro do ano anterior, com a meta do mês ou use os valores sem a estação.

**Para se corrigir:** no item b, subtrair o índice em vez de dividir vale 1 ponto. No item c, a resposta precisa usar os 1,6%; sem isso, vale no máximo 2 pontos.

</details>

### 5. Suavizar e medir o erro
*Encontro 5 · aula 9 · conta à mão*

Uma sorveteria vendeu, em quatro meses seguidos, 100, 110, 90 e 130 potes. O dono quer prever o mês 5 com a **suavização exponencial simples**, com α = 0,4. Nesse método:

previsão do próximo mês = α × venda do mês + (1 − α) × previsão do mês

A previsão para o mês 1 foi 100.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule as previsões dos meses 2, 3, 4 e 5. (valor: 4,0 pontos)

b) Calcule o MAE e o RMSE dos meses 2, 3 e 4. (valor: 3,0 pontos)

c) Explique por que o RMSE é maior que o MAE neste caso e em que situação de negócio ele seria a medida mais adequada. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Mês 2: 0,4 × 100 + 0,6 × 100 = 100. Mês 3: 0,4 × 110 + 0,6 × 100 = 104. Mês 4: 0,4 × 90 + 0,6 × 104 = 98,4. Mês 5: 0,4 × 130 + 0,6 × 98,4 = **111,0**.

b) Erros, sem o sinal: 10,0; 14,0; 31,6. MAE = **18,5** e RMSE = **20,8**.

c) O RMSE eleva os erros ao quadrado, e o erro de 31,6 pesa mais que os outros dois juntos. Ele é mais adequado quando um erro grande custa muito mais que vários pequenos, como faltar produto em um feriado.

**Para se corrigir:** no item a, vale 1 ponto por mês; se um erro de conta passar para os meses seguintes, desconte só uma vez.

</details>

### 6. Que previsão contratar?
*Encontro 5 · aula 10 · decisão de negócio*

A Rede Aroeira tem 72 meses de vendas e comparou três métodos. Cada um começou com 48 meses e previu sempre o mês seguinte, até o fim da série.

| Método | MAE (R$ mil) | O que precisa |
|---|---:|---|
| Repetir o mesmo mês do ano anterior | 61,1 | Nada |
| Holt-Winters | 31,4 | Só a série |
| SARIMA com campanha | 16,7 | A série e o calendário de campanhas |

Hoje, o marketing só decide as campanhas em cima da hora. A diretoria estuda fechar o calendário com três meses de antecedência, para planejar as compras do trimestre.

Considerando a situação apresentada, faça o que se pede nos itens a seguir.

a) Determine quantas previsões cada método fez e explique por que os meses foram testados em ordem, sem sorteio. (valor: 3,0 pontos)

b) Recomende um método para a situação atual e justifique. (valor: 4,0 pontos)

c) Discuta se a recomendação muda com o calendário fechado três meses antes. Aponte um limite da tabela para essa decisão. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) 72 − 48 = **24** previsões. A ordem imita o uso real: no dia da previsão, só o passado é conhecido. O sorteio deixaria o futuro ajudar a prever o passado.

b) **Holt-Winters.** O SARIMA com campanha tem o menor erro, mas precisa de uma informação que não existirá no dia da previsão. O Holt-Winters usa só a série e erra cerca de metade do que erra a regra simples.

c) Muda para o **SARIMA com campanha**, porque a informação passa a chegar a tempo. O limite: a tabela mediu o erro **um** mês à frente. Para planejar três meses, é preciso repetir o teste com esse prazo.

**Para se corrigir:** no item b, recomendar o SARIMA só por ter o menor erro vale 1 ponto.

</details>

### 7. Do atraso à probabilidade
*Encontro 6 · aula 11 · conta à mão*

Uma loja de móveis do Cariri vende no crediário e usa uma **regressão logística** simplificada para estimar a chance de um cliente não pagar:

z = −3 + 0,06 × dias de atraso, com p = 1 ÷ (1 + e elevado a −z)

O atraso é o da última parcela. Ao ler o resultado, o gerente disse: “a cada 10 dias de atraso, a chance de não pagar sobe 82%”.

Use, se precisar: e elevado a 2,4 = 11,02; e elevado a 0,6 = 1,82; e elevado a −1,2 = 0,30.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule a chance de não pagar para 10, 40 e 70 dias de atraso. (valor: 4,0 pontos)

b) Determine com quantos dias de atraso a chance chega a 50%. (valor: 2,0 pontos)

c) Corrija a frase do gerente, explicando o que é multiplicado por 1,82 a cada 10 dias. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) z = −2,4, −0,6 e 1,2. As chances são **0,08**, **0,35** e **0,77**.

b) A chance é 50% quando z = 0: 3 ÷ 0,06 = **50 dias**.

c) O que se multiplica por **1,82** é a razão entre não pagar e pagar (*odds*), e não a probabilidade. A probabilidade sobe pouco nas pontas e mais depressa no meio da curva. Uma frase correta: “a cada 10 dias de atraso, a razão entre não pagar e pagar fica 1,82 vez maior”.

**Para se corrigir:** no item a, achar só os valores de z vale 1,5 ponto. No item c, a resposta precisa separar *odds* de probabilidade.

</details>

### 8. A melhor pergunta da árvore
*Encontro 6 · aula 12 · conta à mão*

Uma operadora de planos de saúde acompanhou 50 clientes: 30 ficaram e 20 cancelaram. Uma **árvore de decisão** testou a pergunta “reclamou no último mês?”, que separa a base em dois grupos.

| Grupo | Ficaram | Cancelaram |
|---|---:|---:|
| Não reclamou | 27 | 3 |
| Reclamou | 3 | 17 |

O índice de Gini mede a mistura de um grupo: 1 menos a soma dos quadrados das proporções. Zero indica um grupo sem mistura.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule o Gini antes da pergunta e a média ponderada do Gini depois dela. (valor: 4,0 pontos)

b) Avalie se a pergunta é boa para a árvore, com base no item anterior. (valor: 2,0 pontos)

c) Redija a regra encontrada para a gerente de atendimento, sem termos técnicos, com uma recomendação e um cuidado na interpretação. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Antes: 1 − (0,6² + 0,4²) = **0,48**. Não reclamou: 1 − (0,9² + 0,1²) = 0,18. Reclamou: 1 − (0,15² + 0,85²) = 0,255. Média ponderada: (30 × 0,18 + 20 × 0,255) ÷ 50 = **0,21**.

b) **Sim, é boa:** a mistura caiu de 0,48 para 0,21, menos da metade. Para saber se é a melhor, seria preciso comparar com outras perguntas.

c) Um exemplo: “De cada 20 clientes que reclamam, 17 cancelam. Entre os que não reclamam, são 2 em 20. Ligue primeiro para quem reclamou.” O cuidado: isso não prova que a reclamação **causa** o cancelamento, e a base tem só 50 clientes.

**Para se corrigir:** no item a, usar a média simples dos dois grupos, em vez da ponderada, vale 3 pontos. No item c, a palavra “Gini” na mensagem tira 1 ponto.

</details>

### 9. O modelo que acerta 87%
*Encontro 7 · aula 13 · leitura de resultado*

Uma operadora de internet testou um modelo com 500 clientes, dos quais 50 cancelaram o serviço.

| | Previu que fica | Previu que cancela |
|---|---:|---:|
| **Ficou** | 405 | 45 |
| **Cancelou** | 20 | 30 |

O diretor quer descartar o modelo. O argumento dele: “se eu disser que ninguém cancela, acerto mais do que esse modelo”.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule a acurácia, a precisão, o recall e o F1 do modelo. (valor: 4,0 pontos)

b) Verifique, com um cálculo, se a afirmação do diretor é verdadeira. (valor: 2,0 pontos)

c) Discuta se o modelo deve ser descartado e indique que informação falta para decidir. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Acurácia = 435 ÷ 500 = **87%**. Precisão = 30 ÷ 75 = **40%**. Recall = 30 ÷ 50 = **60%**. F1 = **0,48**.

b) A conta do diretor está certa: 450 ÷ 500 = **90%**, mais que 87%.

c) A conclusão, porém, **não** está certa. Quem diz que ninguém cancela não encontra nenhum dos 50. O modelo encontra 30, com 75 ligações. Quando a classe procurada é rara, a acurácia engana. Faltam o custo de uma ligação, o valor de um cliente mantido e quantos aceitam ficar depois do contato.

**Para se corrigir:** no item c, vale 2 pontos explicar por que a acurácia engana e 2 pontos citar custo e valor.

</details>

### 10. Até onde a árvore deve crescer?
*Encontro 7 · aula 14 · leitura de resultado*

Uma árvore de decisão foi treinada com 2.100 clientes do clube da Rede Aroeira, para prever cancelamentos. A equipe testou quatro profundidades.

| Profundidade | AUC no treino | AUC na validação |
|---:|---:|---:|
| 2 | 0,72 | 0,71 |
| 4 | 0,80 | 0,74 |
| 8 | 0,93 | 0,62 |
| 12 | 0,99 | 0,60 |

Em uma apresentação, um colega mostrou só a coluna do treino e concluiu: “a árvore de profundidade 12 é quase perfeita, com AUC de 0,99”.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Escolha uma profundidade e justifique com os dados. (valor: 3,0 pontos)

b) Explique o que acontece com a árvore à medida que ela cresce, relacionando as duas colunas. (valor: 4,0 pontos)

c) Refute a conclusão do colega em uma mensagem curta, que ele possa entender sem conhecer estatística. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) **4**, porque tem a maior AUC na validação (0,74). A de profundidade 2 fica perto e é mais fácil de explicar; também seria uma escolha defensável.

b) No treino, a AUC sempre sobe. Na validação, ela sobe até a profundidade 4 e depois cai. É o **sobreajuste** (*overfitting*): a árvore passa a decorar os clientes do treino, inclusive o acaso, e vai mal com os que não viu.

c) Um exemplo: “Essa nota é da prova que a árvore já tinha visto. Com clientes novos, ela cai para 0,60, pouco melhor que um sorteio, que daria 0,50.”

**Para se corrigir:** no item a, escolher 8 ou 12 vale zero. No item b, dizer “sobreajuste” sem ler as duas colunas vale 1 ponto.

</details>

### 11. O mesmo modelo, dois negócios
*Encontro 8 · aula 15 · decisão de negócio*

Um modelo de crediário foi testado com 300 clientes, dos quais 67 não pagaram. Quem passa do limiar é recusado.

| Limiar | Bons recusados (FP) | Maus aprovados (FN) | Acurácia |
|---:|---:|---:|---:|
| 0,50 | 8 | 56 | 79% |
| 0,30 | 50 | 39 | 70% |
| 0,20 | 96 | 21 | 61% |

Duas lojas querem usar esse modelo, com custos diferentes:

| Custo por cliente | Mau pagador aprovado | Bom cliente recusado |
|---|---:|---:|
| **Loja A**, de eletrodomésticos | R$ 400 | R$ 80 |
| **Loja B**, de roupas | R$ 150 | R$ 120 |

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule o custo de cada limiar para a loja A e indique o melhor. (valor: 3,0 pontos)

b) Calcule o custo de cada limiar para a loja B e indique o melhor. (valor: 3,0 pontos)

c) Discuta a consequência de as duas lojas escolherem o limiar pela maior acurácia. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Para 0,50, 0,30 e 0,20: R$ 23.040, R$ 19.600 e R$ 16.080. O melhor é **0,20**. Aprovar todos custaria R$ 26.800.

b) Na mesma ordem: R$ 9.360, R$ 11.850 e R$ 14.670. O melhor é **0,50**, só um pouco abaixo de aprovar todos (R$ 10.050).

c) As duas usariam 0,50. Para a loja B, não haveria perda. A loja A gastaria R$ 6.960 a mais neste grupo de clientes, porque a acurácia conta todos os erros como iguais. **O modelo é o mesmo. O que muda é o preço de cada erro.** Em um projeto, o limiar deve ser escolhido com o treino, e o teste serve só para conferir.

**Para se corrigir:** nos itens a e b, vale 2,5 pontos pelos custos e 0,5 pela escolha. No item c, a resposta completa mostra o valor perdido e explica o motivo.

</details>

### 12. Para o projeto: a sua referência
*Encontro 8 · aula 15 · projeto (CP3)*

Um modelo só pode ser chamado de bom em comparação com alguma coisa: a média, o mesmo mês do ano anterior, a classe mais comum ou a regra que a organização já usa. Essa comparação, chamada de referência (*baseline*), deve ser definida antes de treinar qualquer modelo.

Pense no problema do seu grupo. Grupos sem alvo trocam a medida de erro por um **perfil descritivo** da base.

Redija um texto dissertativo, de até 20 linhas, que defenda o plano de avaliação do projeto. Aborde os aspectos a seguir.

a) O tipo de problema, o alvo e a referência simples que o modelo precisa vencer. (valor: 3,0 pontos)

b) A medida de erro e por que ela importa para quem decide. (valor: 2,0 pontos)

c) A forma de separar treino e teste, com justificativa. (valor: 3,0 pontos)

d) O custo de cada tipo de erro, mesmo que estimado. (valor: 2,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

Não há resposta única. Confira com estas perguntas:

- **Referência:** para um valor, a média; para uma série, repetir o mesmo período do ano anterior; para uma classe, dizer sempre a mais comum ou usar a regra atual da organização.
- **Medida:** a classe procurada é rara? Então não use só a acurácia.
- **Separação:** se há datas, o teste é o período mais recente. Nada de sorteio.
- **Preparação:** médias, medianas e escalas foram calculadas só no treino?
- **Custo:** quem estimou? Se foi o grupo, escreva que é uma estimativa e teste um valor maior e um menor.

**Para se corrigir:** um aspecto citado sem justificativa vale metade. Sem uma referência clara, o aspecto a vale no máximo 1 ponto.

</details>
