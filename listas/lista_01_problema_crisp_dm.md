# Lista I – Problema de negócio e CRISP-DM

<!-- Montado por scripts/monta_listas.py. Não edite aqui: mude fontes_listas/. -->

**Análise Preditiva de Negócios (G504)** · Exercícios formativos, **sem nota**. São questões discursivas, no estilo do ENADE: uma situação, os dados e o que se pede.

Responda por escrito, com frases completas e os cálculos. Só depois abra o padrão de resposta. Cada questão vale 10 pontos, que servem **só para você se corrigir**.

Os dados da Rede Aroeira são sintéticos. As outras empresas são exemplos inventados.

### 1. Que pergunta é esta?
*Encontro 1 · aula 1 · decisão de negócio*

A gerente de uma barraca de praia em Fortaleza quer usar os registros de atendimento para organizar melhor o trabalho nos feriados. Em uma reunião, a equipe anotou cinco perguntas:

- **I.** Quantas mesas foram ocupadas em cada domingo de janeiro?
- **II.** Quantos clientes virão no próximo feriado?
- **III.** O movimento caiu por causa da chuva ou da obra na avenida?
- **IV.** Quantos garçons devemos chamar para o feriado?
- **V.** Qual é a chance de um pedido demorar mais de 40 minutos?

As análises de dados podem ser descritivas, diagnósticas, preditivas ou prescritivas.

Considerando a situação apresentada, faça o que se pede nos itens a seguir.

a) Classifique cada uma das cinco perguntas e justifique cada classificação. (valor: 5,0 pontos)

b) Explique a relação entre as perguntas II e IV. (valor: 3,0 pontos)

c) Formule uma nova pergunta preditiva para a barraca, com unidade de análise e prazo. (valor: 2,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) I é **descritiva**: conta o que já aconteceu. II é **preditiva**: estima algo que ainda não se sabe. III é **diagnóstica**: procura o motivo. IV é **prescritiva**: pede uma ação. V é **preditiva**: o resultado é uma chance, mas continua sendo uma previsão.

b) A pergunta IV depende da II. Primeiro se prevê o número de clientes; depois se decide quantos garçons chamar. A previsão só tem valor porque apoia essa decisão.

c) Um exemplo: “Quantas porções de peixe serão pedidas em cada domingo do próximo mês?” A unidade é o domingo, e o prazo é o próximo mês.

**Para se corrigir:** no item a, vale 1 ponto por pergunta, metade se faltar a justificativa. No item c, a pergunta sem prazo ou sem unidade vale metade.

</details>

### 2. Quanto vale prever?
*Encontro 1 · aula 1 · conta à mão*

Uma padaria em Messejana decide à noite quantos bolos fazer para o dia seguinte. Cada bolo que **sobra** custa R$ 2. Cada bolo que **falta** custa R$ 5, pela venda perdida. Hoje, ela faz sempre 65 bolos. Um estagiário propôs usar uma previsão diária. O quadro mostra uma semana de teste.

| | Seg | Ter | Qua | Qui | Sex |
|---|---:|---:|---:|---:|---:|
| Procura | 60 | 75 | 50 | 80 | 65 |
| Previsão | 58 | 78 | 55 | 76 | 66 |

Ao ver o quadro, a dona da padaria comentou: “a previsão errou todos os dias, então não serve”.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Calcule o custo da semana com a regra atual, de 65 bolos por dia. Apresente os cálculos. (valor: 3,0 pontos)

b) Calcule o custo da semana se a padaria fizer a quantidade prevista. Apresente os cálculos. (valor: 3,0 pontos)

c) Avalie o comentário da dona da padaria, usando os resultados dos itens anteriores. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) 10 + 50 + 30 + 75 + 0 = **R$ 165**.

b) 10 + 6 + 10 + 20 + 2 = **R$ 48**.

c) O comentário **não se sustenta**. A previsão errou todos os dias, mas o custo caiu de R$ 165 para R$ 48, uma economia de R$ 117 na semana. A previsão não precisa acertar. Precisa errar menos, em dinheiro, que a regra que já existe. Uma ressalva: cinco dias são poucos, e vale repetir o teste por mais semanas.

**Para se corrigir:** a conta montada certo, com um erro de soma, vale metade do item. No item c, a resposta precisa comparar os dois custos; dizer só “valeu a pena” vale 1 ponto.

</details>

### 3. Da queixa à pergunta
*Encontro 2 · aula 4 · decisão de negócio*

O dono de uma academia em Maracanaú procurou uma equipe de análise de dados com uma queixa: “os alunos estão sumindo”. Ele tem o registro de entradas na catraca, os pagamentos e a data de matrícula de cada aluno. Dois professores têm tempo para conversar com cerca de 30 alunos por mês.

Uma queixa ainda não é uma pergunta que os dados possam responder.

Considerando a situação apresentada, faça o que se pede nos itens a seguir.

a) Explique por que “os alunos estão sumindo” não pode ser usada diretamente como pergunta de um projeto preditivo. (valor: 3,0 pontos)

b) Redija uma pergunta analítica para o caso. Ela deve ter: o que será previsto, a unidade de análise, o prazo e a decisão apoiada. (valor: 5,0 pontos)

c) Indique quem usaria a resposta e o que essa pessoa faria com ela. (valor: 2,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) “Sumir” não é algo que se mede. Pode ser cancelar, atrasar o pagamento ou ficar 30 dias sem vir. A frase também não diz para quem, em que prazo e para decidir o quê.

b) Um exemplo: “Qual é a chance de **cada aluno** **cancelar** **no próximo mês**, para **escolher 30 alunos que os professores vão procurar**?”

c) Os professores recebem a lista no começo do mês e conversam com os 30 alunos de maior risco. “Entender os alunos” não é resposta, porque não é ação.

**Para se corrigir:** no item b, desconte 1 ponto para cada elemento que faltar. Confira: o que será previsto cabe em uma coluna? O prazo tem número? A decisão é uma ação?

</details>

### 4. Linha, alvo e pistas
*Encontro 1 · aula 2 · decisão de negócio*

Uma pousada em Canoa Quebrada perde dinheiro quando um hóspede reserva e não aparece. A dona quer saber, **no momento da reserva**, se o hóspede vai faltar sem avisar. Assim, pode pedir um sinal a quem tem risco alto. O sistema guarda todas as reservas dos últimos três anos, inclusive as de quem faltou.

Antes de escolher uma técnica, a equipe precisa desenhar a base de dados.

Considerando a situação apresentada, faça o que se pede nos itens a seguir.

a) Defina o que é uma linha da base e qual é o alvo. Justifique a escolha da linha. (valor: 4,0 pontos)

b) Proponha três variáveis que podem ajudar na previsão e explique por que elas já são conhecidas no momento da reserva. (valor: 3,0 pontos)

c) Explique se o aprendizado é supervisionado ou não supervisionado. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Cada linha é **uma reserva**, e não um hóspede: a mesma pessoa pode ter várias, com resultados diferentes. O alvo é **faltou sem avisar** (sim ou não).

b) Exemplos: dias entre a reserva e a chegada, forma de pagamento, número de noites, se já se hospedou antes. Todas são preenchidas na própria reserva ou já estavam no cadastro.

c) É **supervisionado**, porque as reservas antigas já mostram quem faltou. O modelo aprende com esses exemplos.

**Para se corrigir:** no item a, usar o hóspede como linha vale metade. No item b, vale 1 ponto por variável. Variável que só existe depois da chegada não vale.

</details>

### 5. Isto já se sabia?
*Encontro 1 · aula 2 · leitura de resultado*

Uma pousada quer prever, no momento da reserva, quais hóspedes vão faltar sem avisar. Um analista treinou um modelo com reservas antigas e apresentou acerto de 99%. Estas são as colunas usadas:

- antecedência da reserva, em dias;
- canal de venda;
- **valor da multa cobrada**;
- número de noites;
- **hora em que o quarto foi liberado**.

A dona ficou animada e quer começar a usar o modelo amanhã.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Identifique o problema do modelo e explique como ele produziu o acerto de 99%. (valor: 5,0 pontos)

b) Descreva o que aconteceria se o modelo fosse usado em uma reserva nova. (valor: 2,0 pontos)

c) Proponha um procedimento para evitar esse problema em outros projetos. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) É **vazamento de dados** (*data leakage*). A multa só é cobrada de quem faltou, e a hora de liberação só existe depois do dia da chegada. O modelo não prevê: ele lê a resposta.

b) No momento da reserva, essas duas colunas estão vazias. Sem elas, o modelo perde a informação em que mais se apoiou, e o acerto deve cair muito.

c) Perguntar de cada coluna: **no dia da decisão, isto já existe?** Retirar as que não existem, treinar de novo e testar em reservas que o modelo não viu. Também vale desconfiar de todo resultado bom demais.

**Para se corrigir:** no item a, citar as duas colunas vale 2 pontos; explicar por que elas entregam a resposta vale os outros 3.

</details>

### 6. A média conta a história inteira?
*Encontro 1 · aula 2 · leitura de resultado*

A Rede Aroeira estudou o gasto anual de 300 clientes, na base `clientes_rfv.csv`.

| Medida | Gasto por ano (R$) |
|---|---:|
| Média | 1.886 |
| Mediana | 1.665 |
| Máximo | 6.682 |

Os 30 clientes que mais gastam são 10% da base e somam 29% do gasto total. Para um material de divulgação, o gerente escreveu: “nosso cliente típico gasta R$ 1.886 por ano”.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Explique por que a média é maior que a mediana. (valor: 3,0 pontos)

b) Avalie a frase do gerente e reescreva-a, se necessário. (valor: 4,0 pontos)

c) Proponha uma ação de negócio para o grupo dos 30 maiores clientes, com base nos dados. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Poucos clientes gastam muito e puxam a média para cima. A mediana só olha quem está no meio da fila e quase não muda com os extremos.

b) A frase **engana**, porque a maioria dos clientes gasta menos que a média. Uma versão melhor: “metade dos nossos clientes gasta até R$ 1.665 por ano”.

c) Cada um desses clientes gasta quase o triplo da média, e perder poucos deles pesa no resultado. Exemplos de ação: atendimento próprio ou contato quando ficarem sem comprar. O benefício deve ser testado em parte do grupo antes de valer para todos.

**Para se corrigir:** no item b, só trocar a média pela mediana, sem explicar, vale metade. No item c, a ação precisa citar um número do enunciado.

</details>

### 7. Quem sumiu?
*Encontro 1 · aula 2 · decisão de negócio*

Dos 300 clientes da base `clientes_rfv.csv`, da Rede Aroeira, 46 não compram há mais de 180 dias. Destes, 43 faziam seis compras ou mais por ano e, juntos, gastavam R$ 81.770 por ano.

A equipe de marketing escreveu no plano do trimestre: “com esta análise preditiva, vamos **recuperar** R$ 81.770”.

Considerando a situação apresentada, faça o que se pede nos itens a seguir.

a) Indique uma decisão que a lista dos 43 clientes pode apoiar. (valor: 2,0 pontos)

b) Critique a promessa de recuperar R$ 81.770. (valor: 4,0 pontos)

c) Discuta se o que foi feito já é análise preditiva e qual é a utilidade dessa lista em um projeto futuro. (valor: 4,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Quem procurar primeiro em uma campanha de retorno.

b) A promessa **não se sustenta**. Esse é o gasto do ano que passou. Alguns clientes voltariam sozinhos, e outros não voltam nem com contato. O valor mostra o tamanho do problema, e não o resultado da campanha. Para estimar o resultado, é preciso testar: contatar uma parte da lista, sorteada, e comparar com a outra.

c) **Ainda não** é análise preditiva. É uma regra simples aplicada ao passado: ninguém estimou a chance de o cliente voltar ou sumir. Ela serve como **referência**: um modelo só vale a pena se for melhor que essa regra.

**Para se corrigir:** no item b, a resposta completa separa o gasto passado do efeito da campanha. No item c, vale 2 pontos dizer que não é previsão e 2 pontos explicar o papel de referência.

</details>

### 8. Onde o projeto se perdeu?
*Encontro 2 · aula 3 · decisão de negócio*

Uma distribuidora de alimentos de Caucaia pediu “um modelo de demanda” a uma equipe de dados. A equipe reuniu três anos de vendas, limpou a base, testou seis modelos e apresentou o melhor, com erro de 8%. Na reunião final, o gerente de compras perguntou: “isso é melhor do que eu faço hoje?” Ninguém soube responder, e o modelo nunca foi usado.

O CRISP-DM organiza um projeto em seis fases: entendimento do negócio, entendimento dos dados, preparação dos dados, modelagem, avaliação e implementação.

Considerando a situação apresentada, faça o que se pede nos itens a seguir.

a) Identifique as fases do CRISP-DM que a equipe executou, relacionando cada uma a um trecho do caso. (valor: 3,0 pontos)

b) Aponte a fase em que nasceu o erro e justifique. (valor: 4,0 pontos)

c) Proponha um critério de sucesso que deveria ter sido combinado no começo do projeto. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) **Entendimento dos dados** (“reuniu três anos de vendas”), **preparação dos dados** (“limpou a base”) e **modelagem** (“testou seis modelos”).

b) No **entendimento do negócio**. Ninguém perguntou que decisão o modelo apoiaria nem como o gerente estima a demanda hoje. O problema só apareceu na avaliação, quando quase todo o trabalho já estava feito.

c) Um exemplo: “errar menos que a estimativa atual do gerente, por loja e por semana, durante dois meses de teste”. O critério precisa de uma comparação com a prática atual, uma medida e um prazo.

**Para se corrigir:** no item b, responder “avaliação” vale 1 ponto: foi onde o erro apareceu, e não onde nasceu. No item c, “ter erro baixo” não vale, porque falta a comparação.

</details>

### 9. Primeira olhada em uma base
*Encontro 2 · aula 4 · leitura de resultado*

Uma analista recebeu a base `lojas_bruta.csv`, da Rede Aroeira, e anotou:

- a base tem 123 linhas para 120 lojas;
- a coluna `fluxo_dia` tem 9 valores vazios;
- o maior faturamento é R$ 1.812 mil, e o segundo maior, R$ 356,7 mil.

Depois, a nota fiscal mostrou que o maior faturamento era, na verdade, dez vezes menor. Com a correção, a média das lojas passou de R$ 205,8 mil para R$ 192,2 mil.

Com base nas informações apresentadas, faça o que se pede nos itens a seguir.

a) Apresente duas explicações possíveis para as 123 linhas e descreva como verificar qual delas é a verdadeira. (valor: 4,0 pontos)

b) Explique o que a mudança na média ensina sobre a conferência dos dados. (valor: 3,0 pontos)

c) Diferencie as fases do CRISP-DM em que os problemas são encontrados e corrigidos. Aponte um cuidado que toda correção exige. (valor: 3,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

a) Podem ser linhas repetidas por engano ou lojas medidas em mais de um mês. Para saber, compare as linhas da mesma loja em **todas** as colunas. Se tudo for igual, é repetição, e este é o caso da base. Se a data ou os valores mudarem, são medidas diferentes, e apagar seria um erro.

b) Um único erro de digitação mudou a média em quase R$ 14 mil. Vale olhar o mínimo e o máximo antes de qualquer conta e confirmar o valor estranho na fonte.

c) Encontrar é **entendimento dos dados**; corrigir é **preparação dos dados**. Toda correção precisa de um motivo registrado, para que outra pessoa possa repetir ou contestar.

**Para se corrigir:** no item a, vale 2 pontos pelas duas explicações e 2 pela verificação. Propor apagar as linhas sem verificar vale zero nessa segunda parte.

</details>

### 10. Para o projeto: o teste das cinco respostas
*Encontro 2 · aula 4 · projeto (CP1)*

Na Atividade Vivencial, cada grupo procura uma decisão real de uma organização do Ceará que possa melhorar com dados. Muitos projetos falham antes da primeira linha de código, porque ninguém sabe dizer que decisão vai mudar.

Pense no problema escolhido pelo seu grupo.

Redija um texto dissertativo, de até 20 linhas, que apresente o problema do grupo a uma pessoa de fora da universidade. Aborde os aspectos a seguir.

a) A decisão que vai mudar e quem decide. (valor: 3,0 pontos)

b) O que é uma linha da base e qual é o alvo. Se não houver alvo, o que será observado. (valor: 3,0 pontos)

c) A regra simples que o modelo precisa vencer. (valor: 2,0 pontos)

d) A situação dos dados: se existem, se podem ser usados e se já são conhecidos no dia da decisão. (valor: 2,0 pontos)

<details><summary><b>Padrão de resposta</b></summary>

Não há resposta única. Troque o texto com outro grupo e procure estes sinais de problema:

- a decisão começa com “entender”, “analisar” ou “melhorar”;
- ninguém de fora da universidade usaria a resposta;
- a regra simples não foi citada;
- a base “vai ser conseguida depois”;
- há nome, CPF ou telefone de pessoas nos dados.

Um “não” no último aspecto pede outro problema ou outra base. É melhor descobrir agora que na aula 15.

**Para se corrigir:** cada sinal da lista tira 1 ponto do aspecto a que se refere. Se o leitor de fora não souber dizer qual é a decisão, reescreva o texto.

</details>
