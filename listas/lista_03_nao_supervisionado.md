# Lista III – Grupos, componentes, anomalias e associação

<!-- Montado por scripts/monta_listas.py. Não edite aqui: mude fontes_listas/. -->

**Análise Preditiva de Negócios (G504)** · Exercícios formativos, **sem nota**. São questões discursivas, no estilo do ENADE: uma situação, os dados e o que se pede.

Responda por escrito, com frases completas e os cálculos. Só depois abra o padrão de resposta. Cada questão vale 10 pontos, que servem **só para você se corrigir**.

Os dados da Rede Aroeira são sintéticos. As outras empresas são exemplos inventados.

### 1. Três réguas
*Encontro 8 · aula 16 · conta à mão*

Um mercado quer comparar o comportamento de clientes pelo aplicativo. O cliente A fez 2 compras e usou 3 cupons no mês. O cliente B fez 8 compras e usou 11 cupons.

Na mesma empresa, a fábrica de polpas tem outra necessidade: uma embalagem deve ser recusada se **qualquer** uma das suas medidas estiver muito longe do padrão, mesmo que as outras estejam perfeitas.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule as distâncias de Manhattan, Euclidiana e de Chebyshev entre os clientes A e B. (valor: 4,5 pontos)

b) Escolha a distância mais adequada para a regra da fábrica e justifique. (valor: 3,0 pontos)

c) Explique por que a escolha da distância é também uma decisão de negócio. (valor: 2,5 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) As diferenças são 6 e 8. Manhattan: 6 + 8 = **14**. Euclidiana: raiz de 36 + 64 = **10**. Chebyshev: a maior diferença, **8**.

b) **Chebyshev**, porque só olha a maior diferença. Nas outras, várias medidas boas podem compensar uma ruim, e a embalagem com defeito passaria.

c) Cada distância define o que é “parecido”. Mudar a régua muda quem fica perto de quem e, com isso, quem recebe a mesma oferta ou que peça é recusada. Quem conhece o negócio precisa dizer que diferença importa.

**Para se corrigir:** no item a, vale 1,5 ponto por distância. No item b, citar Chebyshev sem justificar vale 1 ponto.

</details>

### 2. Quem se parece com a Ana?
*Encontro 9 · aula 17 · conta à mão*

Um banco digital quer oferecer à Ana o mesmo produto de investimento usado pelo cliente mais parecido com ela.

| Cliente | Renda (R$) | Idade |
|---|---:|---:|
| Ana | 3.000 | 25 |
| Beto | 3.100 | 60 |
| Caio | 3.600 | 27 |

Na base do banco, o desvio-padrão da renda é R$ 1.000, e o da idade, 12 anos.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule a distância Euclidiana da Ana a Beto e a Caio, sem ajustar a escala, e indique o mais próximo. (valor: 3,0 pontos)

b) Refaça o cálculo, dividindo cada diferença pelo desvio-padrão da variável. (valor: 3,0 pontos)

c) Explique por que o resultado muda e recomende qual dos dois o banco deve usar. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Beto: 106. Caio: 600. O mais próximo é **Beto**.

b) Beto: raiz de 0,1² + 2,92² = 2,92. Caio: raiz de 0,6² + 0,17² = 0,62. Agora é **Caio**.

c) Sem ajuste, só a renda conta, porque os números dela são maiores. Os 35 anos de diferença do Beto quase não aparecem. Dividir pelo desvio-padrão põe as duas variáveis na mesma régua. O banco deve usar a versão ajustada, a menos que tenha um motivo para dar mais peso à renda.

**Para se corrigir:** no item c, dizer só “porque padronizou” vale 1 ponto. A resposta precisa mostrar que a renda dominava a conta.

</details>

### 3. Tamanho, perfil ou presença?
*Encontro 9 · aula 17 · conta à mão*

Uma rede de cafeterias registrou as vendas de um dia em três lojas.

| Loja | Café | Pão | Suco |
|---|---:|---:|---:|
| A | 4 | 2 | 0 |
| B | 8 | 4 | 0 |
| C | 0 | 2 | 4 |

A distância Euclidiana entre A e B é 4,5. A rede também compara cestas de compra. Uma tem {arroz, feijão, óleo}, e a outra, {arroz, feijão, café, leite}.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule a similaridade do cosseno entre A e B e entre A e C. (valor: 4,0 pontos)

b) Explique por que a distância entre A e B não é zero, mesmo com o cosseno igual a 1. (valor: 3,0 pontos)

c) Calcule o índice de Jaccard das duas cestas e indique quando ele é mais adequado que o cosseno. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) A e B: (32 + 8) ÷ (√20 × √80) = 40 ÷ 40 = **1**. A e C: 4 ÷ (√20 × √20) = **0,2**.

b) B vende o dobro de A, na mesma proporção. O cosseno olha o **perfil** de vendas; a distância olha também o **tamanho**. Para escolher o que expor na vitrine, o perfil basta. Para decidir quanto entregar, o tamanho importa.

c) Dois itens em comum, cinco itens diferentes no total: 2 ÷ 5 = **0,4**. O Jaccard é adequado quando só interessa se o item está ou não na cesta, e não a quantidade.

**Para se corrigir:** no item c, dividir por 7, contando os itens comuns duas vezes, vale metade da conta.

</details>

### 4. K-Means em uma linha
*Encontro 9 · aula 18 · conta à mão*

Uma loja de artesanato quer separar cinco clientes em dois grupos, pelo gasto no mês, em centenas de reais: 1, 3, 8, 10 e 12. Ela usou o **K-Means** com K = 2 e centros iniciais em 1 e 3.

O dono, ao ver os centros iniciais tão próximos, perguntou: “o começo ruim não estraga o resultado?”

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Execute as rodadas do algoritmo até os grupos pararem de mudar. Mostre os grupos e os centros de cada rodada. (valor: 4,0 pontos)

b) Calcule a inércia final. (valor: 2,0 pontos)

c) Responda à pergunta do dono e indique um cuidado para usar o K-Means em bases maiores. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) **Rodada 1:** {1} e {3, 8, 10, 12}; novos centros, 1 e 8,25. **Rodada 2:** o 3 está mais perto de 1 que de 8,25 e muda de grupo: {1, 3} e {8, 10, 12}; centros, **2** e **10**. **Rodada 3:** nada muda.

b) 1 + 1 + 4 + 0 + 4 = **10**.

c) Aqui não estragou: depois da primeira rodada, a inércia era 44,75, e o algoritmo se corrigiu até chegar a 10. Mas nem sempre se corrige. O cuidado é testar vários inícios e ficar com a menor inércia.

**Para se corrigir:** no item a, parar na rodada 1 vale 1,5 ponto. No item c, a resposta precisa separar este caso da regra geral.

</details>

### 5. Quantos tipos de loja?
*Encontro 10 · aula 19 · leitura de resultado*

A Rede Aroeira agrupou 24 lojas pelo perfil de vendas, com o K-Means, para planejar as políticas de estoque.

| K | Inércia | Silhueta | Lojas por grupo |
|---:|---:|---:|---|
| 2 | 36,1 | 0,62 | 8, 16 |
| 3 | 12,9 | 0,63 | 7, 8, 9 |
| 4 | 10,7 | 0,55 | 1, 7, 8, 8 |
| 5 | 9,1 | 0,40 | 1, 3, 5, 7, 8 |

A inércia mede a soma das distâncias ao quadrado até o centro do grupo. A silhueta vai de −1 a 1 e é maior quando os grupos são compactos e separados.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Escolha o número de grupos e apresente duas evidências numéricas. (valor: 4,0 pontos)

b) As silhuetas de K = 2 e K = 3 são quase iguais. Formule uma pergunta de negócio que ajude a desempatar e explique como a resposta decidiria. (valor: 3,0 pontos)

c) Analise a coluna “Lojas por grupo” para K = 4 e discuta o que ela revela. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) **K = 3.** A inércia despenca de 36,1 para 12,9 e depois quase não cai. A silhueta é a maior da tabela (0,63).

b) “Os três grupos receberiam políticas diferentes de estoque?” Se dois deles receberem a mesma política, dois grupos bastam. Se cada um precisar de um pedido diferente, ficam três. A diferença de silhueta, sozinha, não decide.

c) Um dos grupos tem **uma loja só**. Isso é um caso isolado, e não um segmento. Vale investigar essa loja: pode ser um erro no dado ou um ponto de venda realmente diferente.

**Para se corrigir:** no item a, vale 2 pontos por evidência. Dizer que a menor inércia é a melhor vale zero, porque ela sempre cai quando K aumenta.

</details>

### 6. Cidades vizinhas
*Encontro 10 · aula 20 · conta à mão*

Uma distribuidora tem cinco pontos de venda em uma rodovia, nos quilômetros 0, 2, 7, 8 e 14, e três vendedores. Ela quer dar a cada vendedor um grupo de pontos próximos e usou o **agrupamento hierárquico com ligação simples**. Nela, a distância entre dois grupos é a dos seus membros mais próximos.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Descreva a ordem em que os grupos se unem e a distância de cada união. (valor: 4,0 pontos)

b) Determine em que altura cortar o dendrograma para obter três grupos e apresente esses grupos. (valor: 3,0 pontos)

c) Avalie se a divisão é boa para os vendedores e aponte uma informação que falta para decidir. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) 7 e 8, a **1** km. 0 e 2, a **2** km. {0, 2} e {7, 8}, a **5** km (de 2 a 7). Por fim, o 14, a **6** km (de 8 a 14).

b) Entre **2 e 5** km: {0, 2}, {7, 8} e {14}.

c) Os grupos são compactos, mas um vendedor ficaria com um ponto só. A divisão pode ser boa ou ruim: depende do volume de vendas, do número de visitas ou do tempo em cada ponto. O algoritmo só conhece a distância.

**Para se corrigir:** no item a, vale 1 ponto por união. No item c, a resposta precisa citar uma informação que não é a distância.

</details>

### 7. Entregas em uma avenida
*Encontro 11 · aula 21 · conta à mão*

Uma empresa de entregas quer abrir um ponto de apoio onde houver concentração de pedidos. Em uma avenida, sete entregas estão nos quilômetros 0; 0,8; 1,6; 2,4; 5,0; 5,5 e 9,0. A empresa usou o **DBSCAN** com raio de 1 km e mínimo de 3 pontos, contando o próprio ponto.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Identifique os pontos de núcleo e justifique. (valor: 3,0 pontos)

b) Determine quantos grupos há e quais pontos são ruído. Explique a situação do par 5,0 e 5,5. (valor: 4,0 pontos)

c) Compare com o que o K-Means faria com K = 2 e discuta qual dos dois métodos serve melhor ao objetivo da empresa. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) **0,8 e 1,6**: cada um tem três pontos no raio, contando ele mesmo. Os demais têm um ou dois.

b) **Um grupo:** 0; 0,8; 1,6 e 2,4. As pontas entram como borda, porque estão perto de um núcleo. **Ruído:** 5,0; 5,5 e 9,0. O par 5,0 e 5,5 está junto, mas são só dois pontos, menos que o mínimo de 3.

c) O K-Means colocaria todo mundo em algum grupo, até a entrega isolada do km 9, e não haveria ruído. Para achar **concentração**, o DBSCAN serve melhor, porque admite que alguns pontos não pertencem a lugar nenhum. O raio e o mínimo, porém, precisam fazer sentido para a operação.

**Para se corrigir:** no item a, incluir as pontas 0 e 2,4 como núcleo vale 1 ponto.

</details>

### 8. Uma nota no lugar de duas
*Encontro 11 · aula 22 · conta à mão*

Um hotel em Jericoacoara mede a satisfação com duas perguntas: “limpeza” e “conforto”. O gerente quer trocar as duas por uma nota só, com a **análise de componentes principais** (PCA). As notas foram padronizadas e têm correlação de 0,8. Com duas variáveis padronizadas, os autovalores são 1 + correlação e 1 − correlação.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule a porcentagem da variação guardada pelo primeiro componente. (valor: 3,0 pontos)

b) Refaça o cálculo supondo correlação zero. (valor: 2,0 pontos)

c) Compare os dois casos e recomende ao gerente quando vale trocar duas perguntas por uma nota. Aponte o que se perde com a troca. (valor: 5,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) 1,8 ÷ 2 = **90%**.

b) 1 ÷ 2 = **50%**: cada componente guarda metade.

c) Vale no primeiro caso. As duas perguntas contam quase a mesma história, e a perda é de 10%. No segundo, juntar joga fora metade da variação. Mesmo no primeiro caso, perde-se a causa: uma nota baixa não diz se o problema é limpeza ou conforto. Por isso, a nota serve para acompanhar, e as perguntas originais, para agir.

**Para se corrigir:** no item c, vale 3 pontos pela comparação com os números e 2 por dizer o que se perde.

</details>

### 9. Dando nome ao componente
*Encontro 12 · aula 23 · leitura de resultado*

O PCA de 24 lojas da Rede Aroeira tem três primeiros componentes com 78%, 16% e 4% da variação. As cargas do primeiro componente são:

| Alimentos | Bebidas | Limpeza | Praia | Fim de semana |
|---:|---:|---:|---:|---:|
| −0,46 | 0,47 | −0,46 | 0,46 | 0,39 |

As quatro primeiras colunas são a participação de cada categoria nas vendas; a última, a das vendas no fim de semana. Uma estagiária refez a análise em outro programa e encontrou os mesmos números, com **todos os sinais trocados**.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Decida quantos componentes guardar e justifique. (valor: 3,0 pontos)

b) Dê um nome ao primeiro componente e descreva uma loja com nota alta e outra com nota baixa. (valor: 4,0 pontos)

c) Explique à estagiária se há erro na análise dela. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) **Dois** guardam 94% da variação, e o terceiro acrescenta só 4%. Para uma nota única, o primeiro já guarda mais de três quartos.

b) Um nome possível é **“perfil de praia”**. Nota alta: muita bebida, artigo de praia e venda no fim de semana. Nota baixa: alimentos e limpeza, como em um mercado de bairro.

c) **Não há erro.** O sinal de um componente é arbitrário. Basta multiplicar as cargas e as notas por −1, ou inverter a leitura: nota alta passa a ser mercado de bairro. O que não pode é misturar as duas versões.

**Para se corrigir:** no item b, o nome precisa combinar com as cargas positivas **e** com as negativas. Olhar só um lado vale metade.

</details>

### 10. O 30 está fora do padrão?
*Encontro 12 · aula 24 · conta à mão*

Uma central de atendimento recebeu, em seis dias, 5, 6, 5, 7, 6 e 30 reclamações. O sistema dispara um alerta quando o Z de um dia passa de 3 e não disparou nenhum. A supervisora desconfiou.

| Média | Desvio-padrão | Mediana | Q1 | Q3 | MAD |
|---:|---:|---:|---:|---:|---:|
| 9,83 | 9,91 | 6 | 5,25 | 6,75 | 1 |

O MAD é a mediana das distâncias até a mediana. O Z robusto é 0,6745 × (valor − mediana) ÷ MAD.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule o Z e o Z robusto do dia com 30 reclamações. (valor: 3,0 pontos)

b) Verifique se o 30 passa do limite superior do IQR, dado por Q3 + 1,5 × (Q3 − Q1). (valor: 2,0 pontos)

c) Explique por que o alerta não disparou e recomende uma mudança. Diga também o que a supervisora deve fazer antes de corrigir o dado. (valor: 5,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Z: (30 − 9,83) ÷ 9,91 = **2,04**, abaixo de 3. Z robusto: 0,6745 × (30 − 6) ÷ 1 = **16,2**, muito acima de 3.

b) Limite: 6,75 + 1,5 × 1,5 = **9**. O 30 passa, e muito.

c) O próprio 30 puxou a média e aumentou o desvio: ele se escondeu. Mediana e quartis quase não se mexem com um extremo. Recomenda-se usar o Z robusto ou o IQR. Antes de corrigir, é preciso investigar: pode ser erro de digitação ou um dia de sistema fora do ar. Encontrar o valor não diz o que ele é.

**Para se corrigir:** no item c, vale 2 pontos pela explicação, 1 pela recomendação e 2 pela investigação. Mandar apagar o 30 sem investigar zera essa última parte.

</details>

### 11. Fila de alertas
*Encontro 13 · aula 25 · decisão de negócio*

De 5.000 compras em um dia, uma administradora de cartões teve 25 fraudes. Um método de detecção de anomalias foi testado com dois tamanhos de fila de análise.

| Alertas | Fraudes encontradas |
|---:|---:|
| 50 | 15 |
| 200 | 20 |

Cada análise custa R$ 20, e cada fraude evitada vale R$ 300. A diretora de segurança prefere a fila de 200, “porque pega mais fraude”. A equipe de atendimento está preocupada com os clientes que terão a compra parada.

Considerando a situação apresentada, faça o que se pede nos itens a seguir.

a) Calcule a precisão e o recall da fila de 50 alertas. (valor: 3,0 pontos)

b) Compare o resultado financeiro das duas filas e avalie a preferência da diretora. (valor: 4,0 pontos)

c) Redija a mensagem que o cliente deve receber quando a compra dele entrar na fila e justifique o tom escolhido com um dado do item a. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Precisão: 15 ÷ 50 = **30%**. Recall: 15 ÷ 25 = **60%**.

b) Com 50: 15 × 300 − 50 × 20 = **R$ 3.500**. Com 200: 20 × 300 − 200 × 20 = **R$ 2.000**. A fila maior pega mais fraudes, mas rende menos: as 150 análises a mais acham só 5. Com estes custos, a fila de **50** é melhor. Se uma fraude custasse bem mais que R$ 300, a diretora poderia ter razão.

c) Um exemplo: “Estamos confirmando a sua compra, por segurança. Responda SIM se foi você.” Sete em cada dez alertas são compras normais. Por isso, a mensagem pede uma confirmação e não acusa. Alerta não é acusação.

**Para se corrigir:** no item c, mensagem com “fraude” ou “suspeita” vale metade.

</details>

### 12. A regra da tapioca
*Encontro 13 · aula 26 · conta à mão*

Um mercado de Juazeiro do Norte analisou 400 cestas de compra, em busca de **regras de associação**.

| Itens | Cestas |
|---|---:|
| Tapioca | 80 |
| Queijo coalho | 100 |
| Leite | 320 |
| Tapioca e queijo coalho | 40 |
| Tapioca e leite | 60 |

O gerente viu que 75% de quem leva tapioca também leva leite e decidiu: “vamos montar uma promoção de tapioca com leite”.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule o suporte, a confiança e o lift da regra tapioca → queijo coalho. (valor: 3,0 pontos)

b) Calcule o lift da regra tapioca → leite e avalie a decisão do gerente. (valor: 4,0 pontos)

c) Proponha uma ação com a regra mais útil e uma forma de verificar se ela funcionou. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Suporte: 40 ÷ 400 = **10%**. Confiança: 40 ÷ 80 = **50%**. Lift: 0,50 ÷ 0,25 = **2**.

b) Confiança: 60 ÷ 80 = **75%**. Lift: 0,75 ÷ 0,80 = **0,94**. A decisão se apoia em um número que engana. O leite está em 80% de todas as cestas. Quem leva tapioca leva leite um pouco **menos** que o cliente comum.

c) A regra útil é a do **queijo**: quem leva tapioca leva queijo com o dobro da frequência do cliente comum. Uma proposta: expor os dois juntos em **algumas** lojas e comparar as vendas com as das outras. A regra mostra que andam juntos, e não que um causa a compra do outro.

**Para se corrigir:** no item b, vale 2 pontos pela conta e 2 por explicar por que a confiança alta engana.

**Para o projeto (CP4):** escreva um resultado do seu grupo neste formato: número, o que ele quer dizer, ação proposta e risco da ação.

</details>
