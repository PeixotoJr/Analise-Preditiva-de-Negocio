# Lista IV – Do modelo à decisão

<!-- Montado por scripts/monta_listas.py. Não edite aqui: mude fontes_listas/. -->

**Análise Preditiva de Negócios (G504)** · Exercícios formativos, **sem nota**. São questões discursivas, no estilo do ENADE: uma situação, os dados e o que se pede.

Responda por escrito, com frases completas e os cálculos. Só depois abra o padrão de resposta. Cada questão vale 10 pontos, que servem **só para você se corrigir**.

Os dados da Rede Aroeira são sintéticos. As outras empresas são exemplos inventados.

### 1. A cadeia da decisão
*Encontro 14 · aula 27 · decisão de negócio*

Uma rede de farmácias tem um modelo que prevê a falta de remédios em cada loja, com AUC de 0,88. Seis meses depois da implantação, as faltas continuam iguais. A previsão chega por e-mail na sexta à noite, e o pedido ao fornecedor é feito na quinta.

A diretoria propôs contratar uma consultoria para **melhorar o modelo**.

Um projeto de dados gera valor quando a cadeia se completa: dado → modelo → decisão → resultado.

Considerando a situação apresentada, faça o que se pede nos itens a seguir.

a) Identifique em que ponto a cadeia se quebra e justifique com um dado do caso. (valor: 3,0 pontos)

b) Avalie a proposta da diretoria e apresente uma alternativa. (valor: 4,0 pontos)

c) Indique uma medida de negócio que a rede deveria acompanhar, além da AUC, e explique por quê. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Quebra entre o **modelo** e a **decisão**: a previsão chega na sexta, um dia depois do pedido.

b) Melhorar o modelo **não resolveria**. Um modelo perfeito na sexta continuaria inútil. A alternativa é de rotina: rodar o modelo na quarta e mandar a lista a quem faz o pedido. É mais barato e mais rápido que a consultoria.

c) O número de faltas por semana ou as vendas perdidas por falta. A AUC diz se o modelo ordena bem as lojas; não diz se alguém agiu nem se o cliente encontrou o remédio.

**Para se corrigir:** no item b, a alternativa precisa mexer no dia, na pessoa ou no processo. Propor outra técnica vale zero.

</details>

### 2. A quem oferecer?
*Encontro 14 · aula 28 · conta à mão*

Uma escola de idiomas de Fortaleza pode oferecer uma aula particular grátis a alunos que pensam em desistir. A oferta custa R$ 15, convence 25% de quem ia sair, e cada aluno mantido vale R$ 200. Um modelo estima a chance de desistência de cada aluno.

O valor esperado de uma oferta é: chance × eficácia × valor do aluno − custo da oferta.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule a partir de que chance de desistência a oferta compensa. (valor: 3,0 pontos)

b) Calcule o valor esperado para alunos com chance de 20%, 35% e 60% e recomende a quem oferecer. (valor: 4,0 pontos)

c) Suponha que a oferta convença só 10%. Calcule o novo limiar e explique o que ele significa para a escola. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) 15 ÷ (0,25 × 200) = **0,30**, ou 30%.

b) 20%: 0,20 × 50 − 15 = **−R$ 5,00**. 35%: **R$ 2,50**. 60%: **R$ 15,00**. Oferecer aos alunos de 35% e 60%; não oferecer ao de 20%.

c) Sobe para 15 ÷ (0,10 × 200) = **0,75**. Com uma ação fraca, só compensa oferecer a quem está quase saindo, e poucos alunos entram na lista. Antes de melhorar o modelo, a escola deveria melhorar a oferta.

**Para se corrigir:** no item b, vale 1 ponto por conta e 1 pela recomendação. No item c, vale 1 ponto pela conta e 2 pela explicação.

</details>

### 3. Quatro estratégias
*Encontro 14 · aula 28 · leitura de resultado*

No clube da Rede Aroeira, uma mensagem com cupom custa R$ 10. A equipe **supõe** que ela convence 20% de quem ia cancelar. Cada cliente mantido vale R$ 300. O quadro compara quatro estratégias em 900 clientes do teste.

| Estratégia | Ofertas | Iam cancelar | Resultado (R$) |
|---|---:|---:|---:|
| Ninguém | 0 | 0 | 0 |
| Todos | 900 | 86 | −3.840 |
| Regra atual: mais de 30 dias sem comprar | 204 | 40 | 360 |
| Modelo, limiar de 0,17 | 138 | 41 | 1.080 |

A coluna “Iam cancelar” conta, entre os que receberam a oferta, quantos de fato cancelariam.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Demonstre, com os cálculos, o resultado da estratégia do modelo. (valor: 2,0 pontos)

b) O modelo e a regra atual alcançam quase o mesmo número de clientes que iam cancelar. Explique de onde vem o ganho do modelo. (valor: 3,0 pontos)

c) Calcule o resultado do modelo se a oferta convencer só 10% e recomende o que fazer antes de adotar a estratégia em toda a rede. (valor: 5,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) 41 × 0,20 × 300 − 138 × 10 = 2.460 − 1.380 = **R$ 1.080**.

b) De **ofertas evitadas**: são 66 a menos para alcançar um cliente a mais. O modelo não acha muito mais gente; ele deixa de gastar com quem não ia sair.

c) 41 × 0,10 × 300 − 1.380 = **−R$ 150**. O ganho vira prejuízo. A recomendação depende de um palpite, a eficácia de 20%. Antes de escalar, é preciso medi-la: sortear um grupo de clientes de risco que **não** recebe a oferta e comparar os cancelamentos.

**Para se corrigir:** no item c, vale 2 pontos pela conta e 3 pela proposta de teste. Sem um grupo de comparação, a proposta vale 1.

</details>

### 4. Um título que conclui
*Encontro 15 · aula 29 · leitura de resultado*

Uma analista da Rede Aroeira vai apresentar à diretora um gráfico com o título “Previsto × realizado – 2026”. Estes são os resultados do ano:

- a previsão mensal errou, em média, 2,2% ao mês;
- a venda do ano ficou 0,7% abaixo do previsto;
- o maior erro foi em dezembro: previsto R$ 1.039,6 mil, realizado R$ 974,3 mil.

A diretora tem três minutos e precisa decidir se usa a previsão para planejar as compras de 2027.

Considerando a situação apresentada, faça o que se pede nos itens a seguir.

a) Critique o título do gráfico e proponha outro, que diga a conclusão. (valor: 3,0 pontos)

b) Redija a mensagem para a diretora em até três frases: achado, evidência e recomendação. (valor: 4,0 pontos)

c) Aponte dois limites da análise que a diretora precisa conhecer. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) O título só descreve o que está no gráfico e deixa a conclusão para quem lê. Um exemplo melhor: **“A previsão acertou o ano, mas exagerou em dezembro”**.

b) Um exemplo: “A previsão serve para planejar as compras do mês. Em 2026, errou 2,2% em média; em dezembro, previu R$ 65 mil a mais do que vendemos. Recomendo usá-la em 2027, com uma revisão do pedido de dezembro no começo do mês.”

c) São só 12 meses de uma rede, e o resultado não garante o próximo ano. Além disso, a previsão depende de o calendário de campanhas ser informado antes.

**Para se corrigir:** no item b, vale 1 ponto pelo achado, 1 pela evidência com número e 2 pela recomendação. Mensagem com MAPE, sem explicar, perde 1 ponto.

</details>

### 5. O painel que manda agir
*Encontro 15 · aula 30 · conta à mão*

O fornecedor de água de coco leva 5 dias para entregar. O painel de estoque de uma rede de lojas mostra só a coluna “Estoque”, em ordem alfabética. A gerente olhou o painel e concluiu: “Cocó, Aldeota e Iracema estão na mesma situação”.

| Loja | Estoque (unidades) | Venda prevista por dia |
|---|---:|---:|
| Aldeota | 146 | 47 |
| Barra | 285 | 19 |
| Centro | 542 | 57 |
| Cocó | 140 | 26 |
| Iracema | 148 | 36 |

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule quantos dias dura o estoque de cada loja e indique quais precisam de pedido hoje. (valor: 4,0 pontos)

b) Explique por que a conclusão da gerente está errada. (valor: 2,0 pontos)

c) Proponha duas mudanças no painel e justifique cada uma. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Em dias: Aldeota, 3,1; Iracema, 4,1; Cocó, 5,4; Centro, 9,5; Barra, 15,0. Precisam de pedido **Aldeota e Iracema**: o estoque acaba antes de a entrega chegar. Cocó, com 5,4 dias, está no limite e merece atenção.

b) As três têm quase o mesmo estoque, mas vendem em ritmos diferentes. O de Aldeota dura cerca de 3 dias, e o de Cocó, mais de 5. A quantidade sozinha não mostra a urgência.

c) Mostrar **dias de cobertura** no lugar de unidades, porque é o número que decide. Ordenar da loja mais urgente para a mais tranquila, para que a primeira linha seja a primeira ação. Também vale marcar as lojas abaixo de 5 dias com cor **e** palavra, porque nem todos distinguem as cores.

**Para se corrigir:** no item c, vale 1 ponto por mudança e 1 por justificativa. Mudança só de aparência, sem ligação com a decisão, vale zero.

</details>

### 6. O arquivo do mês
*Encontro 16 · aula 31 · decisão de negócio*

O modelo de cancelamento do clube da Rede Aroeira recebe um arquivo todo mês e devolve a lista de clientes a contatar. No arquivo deste mês, chegaram quatro situações:

- **I.** duas linhas com `compras_mes` vazio;
- **II.** um cliente com −4 dias sem comprar;
- **III.** um cliente com 72 meses de clube, bem acima da média de 22;
- **IV.** a coluna `dias_sem_comprar` em **semanas**, para todos os clientes.

O programa atual só confere se cada valor está entre o mínimo e o máximo aceitáveis.

Considerando a situação apresentada, faça o que se pede nos itens a seguir.

a) Decida, para cada situação, se o programa deve seguir, mandar para conferência ou parar tudo. Justifique. (valor: 4,0 pontos)

b) Identifique a situação que a conferência atual não percebe e explique por que ela é a mais perigosa. (valor: 3,0 pontos)

c) Proponha uma conferência adicional que perceba essa situação. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) I: **conferência** das duas linhas, porque falta um dado. II: **conferência**, porque o valor é impossível. III: **seguir**, porque 72 meses é raro, mas possível. IV: **parar tudo**, porque o arquivo inteiro está errado.

b) A **IV**. Os valores em semanas são menores e cabem na faixa normal de dias, então nada parece errado. É a mais perigosa porque atinge todos os clientes: quem está sumido pareceria ativo e ficaria fora da lista.

c) Comparar a **média** de cada coluna com a do treino e parar se a diferença for grande. Em semanas, a média cairia para cerca de um sétimo.

**Para se corrigir:** no item a, vale 1 ponto por situação, metade sem justificativa. No item c, a proposta precisa olhar a coluna inteira, e não linha por linha.

</details>

### 7. O mundo mudou?
*Encontro 16 · aula 32 · conta à mão*

Um modelo de cancelamento está em uso há oito meses. A equipe comparou a fração de clientes em cada faixa de dias sem comprar, no treino e agora.

| Faixa | Treino | Agora |
|---|---:|---:|
| Até 15 dias | 0,60 | 0,45 |
| 16 a 45 dias | 0,30 | 0,30 |
| Mais de 45 dias | 0,10 | 0,25 |

O **PSI** soma, para cada faixa, (agora − treino) × ln(agora ÷ treino). Leitura usual: até 0,10, estável; de 0,10 a 0,25, atenção; acima de 0,25, mudou muito.

Use ln(0,45 ÷ 0,60) = −0,288 e ln(0,25 ÷ 0,10) = 0,916.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule o PSI e classifique o resultado. (valor: 4,0 pontos)

b) Descreva o que mudou no comportamento dos clientes e indique o primeiro passo da equipe. (valor: 3,0 pontos)

c) Para outra variável, o uso do aplicativo, o PSI foi zero. Discuta se isso garante que o modelo continua bom. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) (−0,15 × −0,288) + 0 + (0,15 × 0,916) = 0,043 + 0 + 0,137 = **0,18**. O resultado pede **atenção**.

b) Mais clientes estão sumidos: a faixa acima de 45 dias passou de 10% para 25%. O primeiro passo é investigar o motivo: erro no dado, época do ano ou mudança real. Refazer o modelo vem depois.

c) **Não garante.** O PSI só olha as entradas. A relação entre o aplicativo e o cancelamento pode mudar sem que ninguém mude de faixa. Isso só aparece nos acertos, medidos depois, quando se sabe quem cancelou.

**Para se corrigir:** no item a, vale 3 pontos pela conta e 1 pela classificação. No item b, propor treinar de novo sem investigar vale 1 ponto.

</details>

### 8. Duas regiões, um modelo
*Encontro 17 · aula 33 · conta à mão*

Uma financeira usa um modelo para aprovar crédito. A região do cliente **não** é uma variável do modelo.

| Região | Pedidos | Aprovados |
|---|---:|---:|
| A | 300 | 240 |
| B | 200 | 90 |

Uma regra prática, usada nos Estados Unidos em seleção de empregados, manda investigar quando a razão entre as taxas de dois grupos fica abaixo de 0,80. Ela não é regra da lei brasileira, mas serve de sinal.

Questionado sobre o resultado, o analista respondeu: “o modelo não usa a região, então é justo”.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule a taxa de aprovação de cada região e a razão entre elas. Interprete o resultado. (valor: 3,0 pontos)

b) Calcule quantas aprovações a mais a região B precisaria para a razão chegar a 0,80, mantida a taxa da região A. (valor: 2,0 pontos)

c) Conteste a resposta do analista e discuta se bastaria aprovar os pedidos calculados no item b. (valor: 5,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) A: **80%**. B: **45%**. Razão: 0,45 ÷ 0,80 = **0,56**, abaixo de 0,80. É um sinal para investigar, e não uma prova de discriminação.

b) 0,80 × 0,80 × 200 = 128; faltam **38**.

c) Outra variável pode **denunciar** a região, como a distância até o centro. Além disso, o histórico usado no treino pode ter tratado a região B com mais rigor, e o modelo repete o passado. Aprovar mais 38 pedidos só para acertar o número também não resolve: sem entender a causa, pode-se dar crédito a quem não consegue pagar e manter o problema. O caminho é procurar a variável, comparar os erros em cada região e rever o histórico.

**Para se corrigir:** no item c, vale 3 pontos por contestar o analista com um motivo concreto e 2 por discutir o ajuste do número.

</details>

### 9. Sem nome, mas não anônimo
*Encontro 17 · aula 33 · leitura de resultado*

**TEXTO I**

Para a Lei Geral de Proteção de Dados (Lei nº 13.709/2018), um dado anonimizado deixa de ser tratado como dado pessoal, a menos que a anonimização possa ser revertida com esforços razoáveis.

**TEXTO II**

Uma empresa divulgou uma pesquisa com 1.000 pessoas, sem nome nem CPF, com bairro, sexo, idade e renda. O quadro mostra quantas pessoas são **únicas**, ou seja, não têm ninguém igual a elas nas colunas indicadas. A base é fictícia (`pesquisa_sem_nome.csv`).

| Colunas conhecidas | Pessoas únicas |
|---|---:|
| Bairro e idade | 62% |
| Bairro, sexo e idade | 80% |
| Bairro e **faixa** de idade (4 faixas) | 1% |

Com base nos textos apresentados, faça o que se pede nos itens a seguir.

a) Um vizinho sabe o bairro, o sexo e a idade de uma pessoa que está na base. Explique o que ele consegue descobrir. (valor: 3,0 pontos)

b) Discuta se retirar nome e CPF tornou a base anônima, relacionando os textos I e II. (valor: 4,0 pontos)

c) O seu grupo recebeu uma base “sem nomes” de uma empresa. Proponha três cuidados antes de publicar o notebook do projeto. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Em **80%** dos casos, ele encontra a linha exata e, com ela, a renda da pessoa.

b) **Não tornou.** Com três informações fáceis de conseguir, a maioria das pessoas pode ser identificada. O esforço é pequeno, e por isso a base não deveria ser tratada como anônima. Trocar a idade por uma faixa ajuda: com o bairro, as pessoas únicas caem de 62% para 1%. Perde-se um pouco de detalhe e ganha-se proteção.

c) Não publicar os dados; trocar valores exatos por faixas; retirar as colunas que o projeto não usa; confirmar a autorização da empresa; apagar do notebook as tabelas que mostram pessoas. Na dúvida, fale com o professor.

**Para se corrigir:** no item b, a resposta precisa usar um número do texto II e a ideia de esforço razoável do texto I. No item c, vale 1 ponto por cuidado.

</details>

### 10. Para o projeto: a página da decisão
*Encontros 17 e 18 · aulas 34 a 36 · projeto (entrega final)*

O parceiro do seu grupo não vai ler o relatório inteiro. Ele vai ler uma página e decidir se muda alguma coisa na segunda-feira.

Redija um texto dissertativo, de até uma página e sem termos técnicos, dirigido ao parceiro do projeto. Aborde os aspectos a seguir.

a) O problema e o que vocês descobriram. (valor: 3,0 pontos)

b) O que vocês recomendam: quem faz, o quê e quando. (valor: 3,0 pontos)

c) Quanto a recomendação pode valer, em comparação com a prática atual. (valor: 2,0 pontos)

d) O que pode dar errado e o que fazer se isso acontecer. (valor: 2,0 pontos)

Depois, peça a alguém de fora da turma que leia e responda: **“o que eu devo fazer na segunda-feira?”**

<details><summary><b>Padrão de resposta</b></summary>

Não há resposta única. Revise com a lista:

- A primeira frase já traz a recomendação?
- Há um número comparado com a **prática atual**, e não só uma medida do modelo?
- O valor estimado diz de que palpite depende?
- Os limites aparecem no texto, e não só no anexo?
- Está escrito quem usa, quando e o que fazer se algo sair do normal?
- O texto evita AUC, silhueta e PCA? Se um termo for necessário, ele é explicado?
- As fontes e o uso de inteligência artificial estão declarados no relatório?

**Para se corrigir:** se a pessoa de fora não souber responder à pergunta da segunda-feira, o aspecto b vale zero. Reescreva a recomendação e peça outra leitura.

</details>
