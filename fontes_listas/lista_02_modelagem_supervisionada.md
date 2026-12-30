# Lista II – Regressão, séries temporais e classificação

### 1. Preencher o vazio
*Encontro 3 · aula 5 · conta à mão*

O fluxo de pessoas por dia, em quatro lojas do **treino**, é 300, 340, 360 e 2.000. Uma quinta loja está sem o dado.

a) Que valor você usaria com a média? E com a mediana? Qual prefere?
b) Um colega calculou a mediana com as lojas do treino **e** do teste. Qual é o problema?

<gabarito>
a) Média: {{fluxo_media}}. Mediana: {{fluxo_mediana}}. Prefira a **mediana**: a média foi puxada pelo 2.000, e nenhuma loja comum tem perto de {{fluxo_media}}. Vale também perguntar se o 2.000 está certo. b) É vazamento. O teste deve fazer o papel do futuro, e o futuro não pode ajudar a preencher o passado.
</gabarito>

### 2. A reta do açaí
*Encontro 3 · aula 5 · conta à mão*

Uma loja de açaí anotou quatro semanas.

| Anúncios (centenas de R$) | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Vendas (R$ mil) | 10 | 13 | 15 | 18 |

a) Calcule a inclinação e o intercepto.
b) Qual é o resíduo da terceira semana?
c) Preveja as vendas com 5 e com 20. Em qual das duas você confia mais?

<gabarito>
a) As médias são 2,5 e 14. Inclinação: 13 ÷ 5 = **{{b1:1}}**. Intercepto: 14 − 2,6 × 2,5 = **{{b0:1}}**. b) A reta prevê 15,3. O resíduo é 15 − 15,3 = **{{residuo3:1}}**, ou seja, R$ 300 a menos que o esperado. c) Com 5: **{{prev5:1}}**. Com 20: **{{prev20:1}}**. A primeira está logo depois do que foi observado, de 1 a 4. A segunda está muito longe, e nada garante que a reta continue.
</gabarito>

### 3. Lendo quatro coeficientes
*Encontros 3 e 4 · aulas 6 e 7 · leitura de resultado*

O modelo das lojas da Rede Aroeira, em R$ mil:

faturamento = {{cb0:1}} + {{cdiv:3}} × divulgação + {{cflu:3}} × fluxo + {{carea:3}} × área + {{cshop:3}} × shopping

a) Quanto deve faturar uma loja de shopping com R$ 8 mil de divulgação, 500 pessoas por dia e 150 m²?
b) Complete: “20 m² a mais estão associados a R$ ___ mil a mais, ___”.
c) Alguém incluiu também o número de vagas. Prevendo as vagas só com as outras variáveis, o R² foi 0,96. Calcule o VIF e diga o que fazer.

<gabarito>
a) {{parcelas}} = **R$ {{loja_nova:0}} mil**. b) “R$ {{mais_area:1}} mil a mais, **mantendo as outras variáveis iguais**.” c) VIF = 1 ÷ (1 − 0,96) = **25**. As vagas repetem o que a área já conta. Fique com uma das duas: o modelo quase não perde e os coeficientes voltam a fazer sentido.
</gabarito>

### 4. Dezembro foi mesmo melhor que julho?
*Encontro 4 · aula 8 · leitura de resultado*

Em 2026, a rede vendeu R$ {{jul:1}} mil em julho e R$ {{dez:1}} mil em dezembro. Os índices sazonais são {{ijul:2}} para julho e {{idez:2}} para dezembro.

a) Quanto dezembro vendeu a mais que julho, em porcentagem?
b) Retire o efeito da estação dos dois meses e compare de novo.
c) O diretor quer dar um prêmio pelo “salto de dezembro”. O que você diz?

<gabarito>
a) **{{dif:0}}%** a mais. b) Julho: {{jul:1}} ÷ {{ijul:2}} = **{{jul_aj:0}}**. Dezembro: {{dez:1}} ÷ {{idez:2}} = **{{dez_aj:0}}**. A diferença cai para **{{dif_aj:1}}%**. c) Quase todo o salto é o calendário: dezembro sempre vende mais. Para premiar, compare com dezembro do ano anterior ou use os valores sem a estação.
</gabarito>

### 5. Suavizar e medir o erro
*Encontro 5 · aula 9 · conta à mão*

As vendas de quatro meses foram 100, 110, 90 e 130. Use suavização exponencial com α = 0,4. A primeira previsão, para o mês 1, é 100.

a) Calcule as previsões dos meses 2, 3 e 4 e a do mês 5.
b) Calcule o MAE e o RMSE dos meses 2, 3 e 4.
c) Por que o RMSE é maior?

<gabarito>
a) Mês 2: 0,4 × 100 + 0,6 × 100 = {{s2:0}}. Mês 3: 0,4 × 110 + 0,6 × 100 = {{s3:0}}. Mês 4: 0,4 × 90 + 0,6 × 104 = {{s4:1}}. Mês 5: 0,4 × 130 + 0,6 × 98,4 = **{{s5:1}}**. b) Erros: {{serros}}. MAE = **{{smae:1}}** e RMSE = **{{srmse:1}}**. c) O RMSE eleva os erros ao quadrado. O erro de 31,6 pesa mais que os outros dois juntos.
</gabarito>

### 6. Que previsão contratar?
*Encontro 5 · aula 10 · decisão de negócio*

São 72 meses de vendas. Cada método começou com 48 meses e previu sempre o mês seguinte, até o fim da série.

| Método | MAE (R$ mil) | O que precisa |
|---|---:|---|
| Repetir o mesmo mês do ano anterior | {{bt_ing:1}} | Nada |
| Holt-Winters | {{bt_hw:1}} | Só a série |
| SARIMA com campanha | {{bt_sar:1}} | A série e o calendário de campanhas |

a) Quantas previsões cada método fez?
b) O marketing só decide as campanhas em cima da hora. Que método você recomenda?
c) E se o calendário for fechado com três meses de antecedência?

<gabarito>
a) 72 − 48 = **24**. b) **Holt-Winters.** O SARIMA com campanha precisa de uma informação que não existirá no dia da previsão. O Holt-Winters erra cerca de metade do que erra a regra simples. c) **SARIMA com campanha**: agora a informação chega a tempo. Mas a tabela mediu o erro **um** mês à frente. Para planejar três meses, repita o teste com esse prazo.
</gabarito>

### 7. Do atraso à probabilidade
*Encontro 6 · aula 11 · conta à mão*

Em um modelo simplificado de crediário, z = −3 + 0,06 × dias de atraso.

a) Calcule a chance de não pagar com 10, 40 e 70 dias de atraso.
b) Com quantos dias a chance chega a 50%?
c) O que acontece com a razão entre não pagar e pagar (*odds*) a cada 10 dias a mais?

<gabarito>
a) z = {{z10:1}}, {{z40:1}} e {{z70:1}}. As chances são **{{p10:2}}**, **{{p40:2}}** e **{{p70:2}}**. b) A chance é 50% quando z = 0: 3 ÷ 0,06 = **{{dias_meio}} dias**. c) É multiplicada por e elevado a 0,6, ou **{{odds10:2}}**. Isso não vale para a probabilidade. De 10 para 20 dias, a probabilidade não sobe 82%.
</gabarito>

### 8. A melhor pergunta da árvore
*Encontro 6 · aula 12 · conta à mão*

De 50 clientes de um plano de saúde, 30 ficaram e 20 cancelaram. A pergunta “reclamou no último mês?” separa a base em dois grupos:

| Grupo | Ficaram | Cancelaram |
|---|---:|---:|
| Não reclamou | 27 | 3 |
| Reclamou | 3 | 17 |

a) Calcule o Gini antes e depois da pergunta.
b) A pergunta é boa?
c) Escreva a regra para a gerente, sem termos técnicos.

<gabarito>
a) Antes: 1 − (0,6² + 0,4²) = **{{g0:2}}**. Não reclamou: 1 − (0,9² + 0,1²) = {{ga:2}}. Reclamou: 1 − (0,15² + 0,85²) = {{gb:3}}. Média ponderada: (30 × 0,18 + 20 × 0,255) ÷ 50 = **{{gdepois:2}}**. b) **Sim:** a mistura caiu para menos da metade. c) “De cada 20 clientes que reclamam, 17 cancelam. Entre os que não reclamam, são 2 em 20. Ligue primeiro para quem reclamou.” Isso não prova que a reclamação **causa** o cancelamento.
</gabarito>

### 9. O modelo que acerta 87%
*Encontro 7 · aula 13 · leitura de resultado*

Uma operadora testou um modelo com 500 clientes, dos quais 50 cancelaram.

| | Previu que fica | Previu que cancela |
|---|---:|---:|
| **Ficou** | 405 | 45 |
| **Cancelou** | 20 | 30 |

a) Calcule acurácia, precisão, recall e F1.
b) Qual seria a acurácia de dizer que ninguém cancela?
c) O diretor quer descartar o modelo, porque “ele acerta menos que não fazer nada”. Concorda?

<gabarito>
a) Acurácia = 435 ÷ 500 = **{{acu:0}}%**. Precisão = 30 ÷ 75 = **{{pre:0}}%**. Recall = 30 ÷ 50 = **{{rec:0}}%**. F1 = **{{f1:2}}**. b) 450 ÷ 500 = **{{preguica:0}}%**. c) **Não.** Quem diz que ninguém cancela não encontra nenhum dos 50. O modelo encontra 30, com 75 ligações. Se vale a pena, depende do custo de uma ligação e do valor de um cliente mantido.
</gabarito>

### 10. Até onde a árvore deve crescer?
*Encontro 7 · aula 14 · leitura de resultado*

Uma árvore foi treinada com 2.100 clientes do clube da Rede Aroeira.

| Profundidade | AUC no treino | AUC na validação |
|---:|---:|---:|
| 2 | {{tr2:2}} | {{va2:2}} |
| 4 | {{tr4:2}} | {{va4:2}} |
| 8 | {{tr8:2}} | {{va8:2}} |
| 12 | {{tr12:2}} | {{va12:2}} |

a) Que profundidade você escolhe? Por quê?
b) O que acontece com a árvore de profundidade 12?
c) Um colega mostrou só a coluna do treino e disse que a AUC é {{tr12:2}}. O que você pergunta?

<gabarito>
a) **4**: tem a maior AUC na validação. A de profundidade 2 fica perto e é mais fácil de explicar; também seria uma escolha defensável. b) **Sobreajuste.** Ela decora o treino e vai mal em clientes que não viu. c) “E em clientes que o modelo nunca viu?” Na validação, a mesma árvore cai para {{va12:2}}.
</gabarito>

### 11. O mesmo modelo, dois negócios
*Encontro 8 · aula 15 · decisão de negócio*

Um modelo de crediário foi testado com 300 clientes, dos quais 67 não pagaram. Quem passa do limiar é recusado.

| Limiar | Bons recusados (FP) | Maus aprovados (FN) | Acurácia |
|---:|---:|---:|---:|
| 0,50 | {{fp50}} | {{fn50}} | {{acu50:0}}% |
| 0,30 | {{fp30}} | {{fn30}} | {{acu30:0}}% |
| 0,20 | {{fp20}} | {{fn20}} | {{acu20:0}}% |

a) **Loja A**, de eletrodomésticos: cada mau pagador aprovado custa R$ 400, e cada bom cliente recusado, R$ 80. Qual limiar custa menos?
b) **Loja B**, de roupas: R$ 150 e R$ 120. Qual limiar custa menos?
c) O que aconteceria se as duas escolhessem pela acurácia?

<gabarito>
a) Custos: R$ {{c50}}, R$ {{c30}} e R$ {{c20}}. O melhor é **0,20**. Aprovar todos custaria R$ {{c_todos}}. b) Custos: R$ {{d50}}, R$ {{d30}} e R$ {{d20}}. O melhor é **0,50**, só um pouco abaixo de aprovar todos (R$ {{d_todos}}). c) As duas usariam 0,50. Para a loja B, tudo bem. A loja A perderia R$ {{c_dif}} a mais neste grupo de clientes. **O modelo é o mesmo. O que muda é o preço de cada erro.**

Em um projeto, escolha o limiar com o treino e use o teste só para conferir.
</gabarito>

### 12. Para o projeto: a sua referência
*Encontro 8 · aula 15 · projeto (CP3)*

Complete a tabela para o problema do grupo.

| Item | Resposta |
|---|---|
| Tipo de problema e alvo | |
| Referência simples que o modelo precisa vencer | |
| Medida de erro, e por que ela importa para quem decide | |
| Como separar treino e teste | |
| Custo de cada tipo de erro, mesmo que estimado | |

Grupos sem alvo trocam a medida de erro por um **perfil descritivo** da base.

<gabarito>
Confira com estas perguntas:

- **Referência:** para um valor, a média; para uma série, repetir o mesmo período do ano anterior; para uma classe, dizer sempre a mais comum ou usar a regra atual da empresa.
- **Separação:** se há datas, o teste é o período mais recente. Nada de sorteio.
- **Medida:** a classe procurada é rara? Então não use só a acurácia.
- **Custo:** quem estimou? Se foi o grupo, escreva que é uma estimativa e teste um valor maior e um menor.
- **Preparação:** médias, medianas e escalas foram calculadas só no treino?
</gabarito>
