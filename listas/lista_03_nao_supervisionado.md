# Lista III – Grupos, componentes, anomalias e associação

<!-- Montado por scripts/monta_listas.py. Não edite aqui: mude fontes_listas/. -->

**Análise Preditiva de Negócios (G504)** · Exercícios formativos, **sem nota**. Resolva primeiro e só depois abra o gabarito.

Os dados da Rede Aroeira são sintéticos. As outras empresas são exemplos inventados.

### 1. Três réguas
*Encontro 8 · aula 16 · conta à mão*

O cliente A fez 2 compras e usou 3 cupons. O cliente B fez 8 compras e usou 11 cupons.

a) Calcule as distâncias de Manhattan, Euclidiana e de Chebyshev.  
b) Uma peça é recusada se **qualquer** medida estiver muito fora do padrão. Qual das três distâncias combina com essa regra?

<details><summary><b>Gabarito comentado</b></summary>

a) As diferenças são 6 e 8. Manhattan: 6 + 8 = **14**. Euclidiana: raiz de 36 + 64 = **10**. Chebyshev: a maior diferença, **8**.

b) **Chebyshev**, porque só olha a maior diferença. Nas outras, uma medida boa pode compensar uma ruim.

</details>

### 2. Quem se parece com a Ana?
*Encontro 9 · aula 17 · conta à mão*

| Cliente | Renda (R$) | Idade |
|---|---:|---:|
| Ana | 3.000 | 25 |
| Beto | 3.100 | 60 |
| Caio | 3.600 | 27 |

O desvio-padrão da renda é R$ 1.000, e o da idade, 12 anos.

a) Sem ajustar a escala, quem está mais perto da Ana, pela distância Euclidiana?  
b) E dividindo cada diferença pelo desvio-padrão?  
c) Por que o resultado muda?

<details><summary><b>Gabarito comentado</b></summary>

a) Beto: 106. Caio: 600. O mais perto é **Beto**.

b) Beto: raiz de 0,1² + 2,92² = 2,92. Caio: raiz de 0,6² + 0,17² = 0,62. Agora é **Caio**.

c) Sem ajuste, só a renda conta, porque os números dela são maiores. Os 35 anos de diferença do Beto quase não aparecem. Padronizar põe as duas variáveis na mesma régua.

</details>

### 3. Tamanho, perfil ou presença?
*Encontro 9 · aula 17 · conta à mão*

Três lojas venderam, em um dia, estas quantidades de café, pão e suco: A (4, 2, 0), B (8, 4, 0) e C (0, 2, 4).

a) Calcule o cosseno entre A e B e entre A e C.  
b) A distância entre A e B é 4,5. Por que ela não é zero, se o cosseno é 1?  
c) Uma cesta tem {arroz, feijão, óleo}, e outra, {arroz, feijão, café, leite}. Qual é o Jaccard?

<details><summary><b>Gabarito comentado</b></summary>

a) A e B: (32 + 8) ÷ (√20 × √80) = 40 ÷ 40 = **1**. A e C: 4 ÷ (√20 × √20) = **0,2**.

b) B vende o dobro de A, na mesma proporção. O cosseno olha o **perfil**; a distância olha também o **tamanho**.

c) Dois itens em comum, cinco itens diferentes no total: 2 ÷ 5 = **0,4**.

</details>

### 4. K-Means em uma linha
*Encontro 9 · aula 18 · conta à mão*

Cinco clientes gastaram, em centenas de reais: 1, 3, 8, 10 e 12. Use K = 2, com centros iniciais em 1 e 3.

a) Faça as rodadas até os grupos pararem de mudar.  
b) Quais são os centros finais e a inércia?  
c) O que mudou da primeira rodada para a última?

<details><summary><b>Gabarito comentado</b></summary>

a) **Rodada 1:** {1} e {3, 8, 10, 12}; novos centros, 1 e 8,25. **Rodada 2:** o 3 está mais perto de 1 que de 8,25 e muda de grupo: {1, 3} e {8, 10, 12}; centros, 2 e 10. **Rodada 3:** nada muda.

b) Centros **2** e **10**. Inércia: 1 + 1 + 4 + 0 + 4 = **10**.

c) Depois da primeira rodada, a inércia era 44,75. O início ruim se corrigiu aqui, mas nem sempre se corrige: por isso se testam vários inícios.

</details>

### 5. Quantos tipos de loja?
*Encontro 10 · aula 19 · leitura de resultado*

As 24 lojas de `lojas_perfil.csv` foram agrupadas pelo perfil de vendas, com K-Means.

| K | Inércia | Silhueta | Lojas por grupo |
|---:|---:|---:|---|
| 2 | 36,1 | 0,62 | 8, 16 |
| 3 | 12,9 | 0,63 | 7, 8, 9 |
| 4 | 10,7 | 0,55 | 1, 7, 8, 8 |
| 5 | 9,1 | 0,40 | 1, 3, 5, 7, 8 |

a) Que K você escolhe? Dê duas evidências numéricas.  
b) A silhueta de K = 2 é quase igual à de K = 3. Que pergunta de negócio desempata?  
c) O que há de estranho com K = 4?

<details><summary><b>Gabarito comentado</b></summary>

a) **K = 3.** A inércia despenca de 36,1 para 12,9 e depois quase não cai. A silhueta é a maior da tabela (0,63).

b) “Os três grupos receberiam políticas diferentes de estoque?” Se dois deles recebem a mesma, dois grupos bastam. A diferença de silhueta, sozinha, não decide.

c) Um dos grupos tem **uma loja só**. Isso é um caso isolado, e não um segmento.

</details>

### 6. Cidades vizinhas
*Encontro 10 · aula 20 · conta à mão*

Cinco pontos de venda ficam em uma rodovia, nos quilômetros 0, 2, 7, 8 e 14. Use o agrupamento hierárquico com **ligação simples**.

a) Em que ordem os grupos se unem, e a que distância?  
b) Em que altura cortar para ter três grupos? Quais são eles?

<details><summary><b>Gabarito comentado</b></summary>

a) 7 e 8, a **1** km. 0 e 2, a **2** km. {0, 2} e {7, 8}, a **5** km (de 2 a 7). Por fim, o 14, a **6** km (de 8 a 14).

b) Entre **2 e 5**: {0, 2}, {7, 8} e {14}. Na ligação simples, a distância entre dois grupos é a dos seus membros mais próximos.

</details>

### 7. Entregas em uma avenida
*Encontro 11 · aula 21 · conta à mão*

Sete entregas estão nos quilômetros 0; 0,8; 1,6; 2,4; 5,0; 5,5 e 9,0. Use o DBSCAN com raio de 1 km e mínimo de 3 pontos, contando o próprio ponto.

a) Quais pontos são núcleo?  
b) Quantos grupos há, e quem é ruído?  
c) Com K-Means e K = 2, haveria ruído?

<details><summary><b>Gabarito comentado</b></summary>

a) **0,8 e 1,6**: cada um tem três pontos no raio, contando ele mesmo.

b) **Um grupo:** 0; 0,8; 1,6 e 2,4. As pontas entram como borda, porque estão perto de um núcleo. **Ruído:** 5,0; 5,5 e 9,0. O par 5,0 e 5,5 está junto, mas são só dois pontos.

c) **Não.** O K-Means coloca todo mundo em algum grupo, até a entrega isolada do km 9.

</details>

### 8. Uma nota no lugar de duas
*Encontro 11 · aula 22 · conta à mão*

Duas variáveis padronizadas têm correlação de 0,8. Nesse caso, os autovalores são 1 + 0,8 e 1 − 0,8.

a) Que porcentagem da variação o primeiro componente guarda?  
b) E se a correlação fosse zero?  
c) Em qual dos dois casos vale trocar as duas variáveis por uma nota?

<details><summary><b>Gabarito comentado</b></summary>

a) 1,8 ÷ 2 = **90%**.

b) 1 ÷ 2 = **50%**: cada componente guarda metade.

c) No primeiro. As duas variáveis contam quase a mesma história, e a perda é de 10%. No segundo, juntar joga fora metade da informação.

</details>

### 9. Dando nome ao componente
*Encontro 12 · aula 23 · leitura de resultado*

O PCA das 24 lojas tem três primeiros componentes com 78%, 16% e 4% da variação. As cargas do primeiro são:

| Alimentos | Bebidas | Limpeza | Praia | Fim de semana |
|---:|---:|---:|---:|---:|
| −0,46 | 0,47 | −0,46 | 0,46 | 0,39 |

a) Quantos componentes você guardaria?  
b) Dê um nome ao primeiro.  
c) Outro programa mostrou os mesmos números com os sinais trocados. Está errado?

<details><summary><b>Gabarito comentado</b></summary>

a) **Dois** guardam 94% da variação. Para uma nota só, o primeiro já guarda mais de três quartos.

b) Um nome possível é **“perfil de praia”**. Nota alta: muita bebida, artigo de praia e venda no fim de semana. Nota baixa: alimentos e limpeza, como em um mercado de bairro.

c) **Não.** O sinal é arbitrário. Basta inverter o nome ou multiplicar tudo por −1.

</details>

### 10. O 30 está fora do padrão?
*Encontro 12 · aula 24 · conta à mão*

As reclamações de seis dias foram 5, 6, 5, 7, 6 e 30. A média é 9,83, o desvio-padrão é 9,91, a mediana é 6, Q1 = 5,25 e Q3 = 6,75.

a) Calcule o Z do 30. Ele passa de 3?  
b) O 30 passa do limite superior do IQR?  
c) Calcule o Z robusto. O MAD é 1.  
d) Por que o Z comum falhou?

<details><summary><b>Gabarito comentado</b></summary>

a) (30 − 9,83) ÷ 9,91 = **2,04**. Não passa.

b) Limite: 6,75 + 1,5 × 1,5 = **9**. Passa, e muito.

c) 0,6745 × (30 − 6) ÷ 1 = **16,2**. Passa.

d) O próprio 30 puxou a média e aumentou o desvio: ele se escondeu. Mediana e quartis quase não se mexem com um extremo. Encontrar o 30 não diz o que fazer: pode ser erro de digitação ou um dia de sistema fora do ar.

</details>

### 11. Fila de alertas
*Encontro 13 · aula 25 · decisão de negócio*

De 5.000 compras em um dia, 25 são fraudes. Um método foi testado com dois tamanhos de fila:

| Alertas | Fraudes encontradas |
|---:|---:|
| 50 | 15 |
| 200 | 20 |

Cada análise custa R$ 20, e cada fraude evitada vale R$ 300.

a) Com 50 alertas, qual é a precisão e qual é o recall?  
b) Qual das filas deixa mais dinheiro?  
c) O que dizer a um cliente que entrou na fila?

<details><summary><b>Gabarito comentado</b></summary>

a) Precisão: 15 ÷ 50 = **30%**. Recall: 15 ÷ 25 = **60%**.

b) Com 50: 15 × 300 − 50 × 20 = **R$ 3.500**. Com 200: 20 × 300 − 200 × 20 = **R$ 2.000**. A fila **menor** rende mais: as 150 análises a mais acham só 5 fraudes.

c) Que a compra está sendo **confirmada**, por segurança. Sete em cada dez alertas são compras normais. Alerta não é acusação.

</details>

### 12. A regra da tapioca
*Encontro 13 · aula 26 · conta à mão*

Em 400 cestas de um mercado, 80 têm tapioca, 100 têm queijo coalho e 40 têm os dois. O leite está em 320 cestas, e 60 têm tapioca e leite.

a) Calcule suporte, confiança e lift de tapioca → queijo.  
b) Calcule a confiança e o lift de tapioca → leite.  
c) Qual das duas regras é útil? O que você proporia?

<details><summary><b>Gabarito comentado</b></summary>

a) Suporte: 40 ÷ 400 = **10%**. Confiança: 40 ÷ 80 = **50%**. Lift: 0,50 ÷ 0,25 = **2**.

b) Confiança: 60 ÷ 80 = **75%**. Lift: 0,75 ÷ 0,80 = **0,94**.

c) A do **queijo**: quem leva tapioca leva queijo com o dobro da frequência do cliente comum. A do leite tem confiança maior, mas o leite está em 80% de todas as cestas. Uma proposta: expor os dois juntos em **algumas** lojas e comparar com as outras. A regra mostra que andam juntos, e não que um causa a compra do outro.

**Para o projeto (CP4):** escreva um resultado do seu grupo neste formato: número, o que ele quer dizer, ação proposta e risco da ação.

</details>
