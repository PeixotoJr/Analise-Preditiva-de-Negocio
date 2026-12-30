# Lista IV – Do modelo à decisão

<!-- Montado por scripts/monta_listas.py. Não edite aqui: mude fontes_listas/. -->

**Análise Preditiva de Negócios (G504)** · Exercícios formativos, **sem nota**. Resolva primeiro e só depois abra o gabarito.

Os dados da Rede Aroeira são sintéticos. As outras empresas são exemplos inventados.

### 1. A cadeia da decisão
*Encontro 14 · aula 27 · decisão de negócio*

Uma rede de farmácias tem um modelo que prevê a falta de remédios em cada loja, com AUC de 0,88. Seis meses depois, as faltas continuam iguais. A previsão chega por e-mail na sexta à noite, e o pedido ao fornecedor é feito na quinta.

a) Complete a cadeia: dado → modelo → decisão → resultado. Onde ela quebra?  
b) Que indicador de negócio deveria ser acompanhado, além da AUC?  
c) Melhorar o modelo resolveria?

<details><summary><b>Gabarito comentado</b></summary>

a) Quebra entre o **modelo** e a **decisão**: a previsão chega um dia depois do pedido.

b) Um indicador que o gestor sente, como o número de faltas por semana ou as vendas perdidas por falta.

c) **Não.** Um modelo perfeito na sexta continuaria inútil. A correção é de rotina: rodar o modelo na quarta e mandar a lista a quem faz o pedido.

</details>

### 2. A quem oferecer?
*Encontro 14 · aula 28 · conta à mão*

Uma escola de idiomas pode oferecer uma aula extra a quem pensa em desistir. A oferta custa R$ 15, convence 25% de quem ia sair, e cada aluno mantido vale R$ 200.

a) A partir de que chance de desistência compensa oferecer?  
b) Calcule o valor esperado para alunos com chance de 20%, 35% e 60%.  
c) Se a oferta convencer só 10%, o que acontece com o limiar?

<details><summary><b>Gabarito comentado</b></summary>

a) 15 ÷ (0,25 × 200) = **0,30**.

b) 20%: 0,20 × 50 − 15 = **−R$ 5,00**, não oferecer. 35%: **R$ 2,50**, oferecer. 60%: **R$ 15,00**, oferecer.

c) Sobe para 15 ÷ 20 = **0,75**. Com uma ação fraca, só vale a pena oferecer a quem está quase saindo.

</details>

### 3. Quatro estratégias
*Encontro 14 · aula 28 · leitura de resultado*

No clube da Rede Aroeira, uma mensagem com cupom custa R$ 10, convence 20% de quem ia cancelar, e cada cliente mantido vale R$ 300. O resultado, em 900 clientes do teste:

| Estratégia | Ofertas | Iam cancelar | Resultado (R$) |
|---|---:|---:|---:|
| Ninguém | 0 | 0 | 0 |
| Todos | 900 | 86 | −3.840 |
| Regra atual: mais de 30 dias sem comprar | 204 | 40 | 360 |
| Modelo, limiar de 0,17 | 138 | 41 | 1.080 |

a) Confira a conta do modelo.  
b) O modelo e a regra atual encontram quase o mesmo número de clientes. De onde vem o ganho?  
c) A eficácia de 20% é um palpite. Com as mesmas ofertas, o que acontece se ela for de 10%?

<details><summary><b>Gabarito comentado</b></summary>

a) 41 × 0,20 × 300 − 138 × 10 = 2.460 − 1.380 = **R$ 1.080**.

b) De **ofertas evitadas**: são 66 a menos para achar um cliente a mais.

c) 41 × 0,10 × 300 − 1.380 = **−R$ 150**. O ganho vira prejuízo. Antes de escalar, meça a eficácia: deixe um grupo sorteado **sem** a oferta e compare.

</details>

### 4. Um título que conclui
*Encontro 15 · aula 29 · leitura de resultado*

Em 2026, a previsão mensal da rede errou, em média, 2,2% ao mês. No ano, a venda ficou 0,7% abaixo do previsto. O maior erro foi em dezembro: previsto R$ 1.039,6 mil, realizado R$ 974,3 mil.

a) O gráfico tem o título “Previsto × realizado – 2026”. Escreva um título que diga a conclusão.  
b) Escreva a mensagem para a diretora em até três frases: achado, evidência e recomendação.  
c) Que limite você deixaria claro?

<details><summary><b>Gabarito comentado</b></summary>

a) Um exemplo: **“A previsão acertou o ano, mas exagerou em dezembro”**.

b) Um exemplo: “A previsão serve para planejar as compras do mês: em 2026, errou 2,2% em média. Em dezembro, previu R$ 65 mil a mais do que vendemos. Recomendo usá-la em 2027, com uma revisão do pedido de dezembro no começo do mês.”

c) São 12 meses de uma rede. O resultado não garante o próximo ano, e a previsão depende de o calendário de campanhas ser informado antes.

</details>

### 5. O painel que manda agir
*Encontro 15 · aula 30 · conta à mão*

O painel de estoque de água de coco mostra:

| Loja | Estoque (unidades) | Venda prevista por dia |
|---|---:|---:|
| Aldeota | 146 | 47 |
| Barra | 285 | 19 |
| Centro | 542 | 57 |
| Cocó | 140 | 26 |
| Iracema | 148 | 36 |

O fornecedor leva 5 dias para entregar.

a) Quantos dias dura o estoque de cada loja?  
b) Que lojas precisam de pedido hoje?  
c) O painel atual só mostra a coluna “Estoque”, em ordem alfabética. Proponha duas mudanças.

<details><summary><b>Gabarito comentado</b></summary>

a) Em dias: Aldeota, 3,1; Iracema, 4,1; Cocó, 5,4; Centro, 9,5; Barra, 15,0.

b) **Aldeota e Iracema**: o estoque acaba antes de a entrega chegar. Cocó, com 5,4 dias, está no limite e merece atenção.

c) Mostrar **dias de cobertura** no lugar de unidades e ordenar da loja mais urgente para a mais tranquila. Marcar as lojas abaixo de 5 dias com cor **e** palavra, porque nem todos distinguem as cores. Repare que a Aldeota tem quase o mesmo estoque que a Iracema, mas dura um dia a menos.

</details>

### 6. O arquivo do mês
*Encontro 16 · aula 31 · decisão de negócio*

O modelo do clube recebe um arquivo todo mês. Neste mês, chegaram quatro situações:

1. duas linhas com `compras_mes` vazio;
2. um cliente com −4 dias sem comprar;
3. um cliente com 72 meses de clube, bem acima da média de 22;
4. a coluna `dias_sem_comprar` veio em **semanas**, para todos os clientes.

a) Para cada uma: seguir, mandar para conferência ou parar tudo?  
b) Qual delas um filtro de mínimo e máximo **não** percebe?  
c) O que mais o programa deveria conferir?

<details><summary><b>Gabarito comentado</b></summary>

a) 1: **conferência** das duas linhas. 2: **conferência**, porque o valor é impossível. 3: **seguir**: 72 meses é raro, mas possível. 4: **parar tudo**, porque o arquivo inteiro está errado.

b) A **4**. Valores entre 0 e 17 cabem na faixa normal de dias.

c) A **média** de cada coluna, comparada com a do treino. Em semanas, a média cairia para cerca de um sétimo.

</details>

### 7. O mundo mudou?
*Encontro 16 · aula 32 · conta à mão*

A fração de clientes em cada faixa de dias sem comprar, no treino e agora:

| Faixa | Treino | Agora |
|---|---:|---:|
| Até 15 dias | 0,60 | 0,45 |
| 16 a 45 dias | 0,30 | 0,30 |
| Mais de 45 dias | 0,10 | 0,25 |

a) Calcule o PSI. Use ln(0,45 ÷ 0,60) = −0,288 e ln(0,25 ÷ 0,10) = 0,916.  
b) Interprete: até 0,10, estável; de 0,10 a 0,25, atenção; acima de 0,25, mudou muito.  
c) O PSI ficou em zero para `usa_app`. Isso garante que o modelo continua bom?

<details><summary><b>Gabarito comentado</b></summary>

a) (−0,15 × −0,288) + 0 + (0,15 × 0,916) = 0,043 + 0 + 0,137 = **0,18**.

b) **Atenção:** mais clientes estão sumidos. Investigue o motivo antes de refazer o modelo.

c) **Não.** O PSI só olha as entradas. A relação com o cancelamento pode mudar sem que ninguém mude de faixa. Isso só aparece nos acertos, medidos depois.

</details>

### 8. Duas regiões, um modelo
*Encontro 17 · aula 33 · conta à mão*

Um modelo de crédito aprovou 240 de 300 pedidos da região A e 90 de 200 da região B. A região **não** é uma variável do modelo.

a) Calcule a taxa de aprovação de cada região e a razão entre elas.  
b) Quantas aprovações a mais a região B precisaria para a razão chegar a 0,80?  
c) O analista diz: “o modelo não usa a região, então é justo”. Responda.

<details><summary><b>Gabarito comentado</b></summary>

a) A: **80%**. B: **45%**. Razão: 0,45 ÷ 0,80 = **0,56**, abaixo de 0,80.

b) 0,80 × 0,80 × 200 = 128; faltam **38**.

c) Outra variável pode **denunciar** a região, como a distância até o centro. Além disso, o histórico pode ter tratado a região B com mais rigor. A razão baixa não prova discriminação, mas obriga a investigar. Forçar o número sem entender a causa também não resolve.

</details>

### 9. Sem nome, mas não anônimo
*Encontro 17 · aula 33 · leitura de resultado*

A base `pesquisa_sem_nome.csv` tem 1.000 pessoas fictícias, sem nome nem CPF. Quantas são **únicas**, ou seja, não têm ninguém igual a elas?

| Colunas conhecidas | Pessoas únicas |
|---|---:|
| Bairro e idade | 62% |
| Bairro, sexo e idade | 80% |
| Bairro e **faixa** de idade (4 faixas) | 1% |

a) Um vizinho sabe o bairro, o sexo e a idade de alguém. O que ele consegue descobrir?  
b) Por que a faixa de idade ajuda?  
c) O seu grupo recebeu uma base “sem nomes” de uma empresa. O que fazer antes de publicar o notebook?

<details><summary><b>Gabarito comentado</b></summary>

a) Em **80%** dos casos, se a pessoa estiver na base, ele encontra a linha exata e, com ela, a renda da pessoa.

b) Na faixa, muitas pessoas ficam iguais. Perde-se um pouco de detalhe e ganha-se proteção.

c) Não publicar os dados. Trocar valores exatos por faixas, retirar as colunas que o projeto não usa e confirmar a autorização. Na dúvida, fale com o professor. O notebook pode ser publicado sem a base e sem as tabelas que mostram pessoas.

</details>

### 10. Para o projeto: a página da decisão
*Encontros 17 e 18 · aulas 34 a 36 · projeto (entrega final)*

Escreva uma página para o parceiro do grupo, sem termos técnicos, com cinco partes: o problema, o que vocês descobriram, o que recomendam, quanto isso pode valer e o que pode dar errado.

Depois, peça a alguém de fora da turma que leia e responda: **“o que eu devo fazer na segunda-feira?”**

<details><summary><b>Gabarito comentado</b></summary>

Revise com a lista:

- A primeira frase já traz a recomendação?
- Há um número comparado com a **prática atual**, e não só uma medida do modelo?
- O valor estimado diz de que palpite depende?
- Os limites aparecem no texto, e não só no anexo?
- Está escrito quem usa, quando e o que fazer se algo sair do normal?
- O texto evita AUC, silhueta e PCA? Se um termo for necessário, ele é explicado?
- As fontes e o uso de inteligência artificial estão declarados no relatório?

Se a pessoa de fora não souber responder à pergunta da segunda-feira, reescreva a recomendação.

</details>
