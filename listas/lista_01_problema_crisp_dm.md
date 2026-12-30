# Lista I – Problema de negócio e CRISP-DM

<!-- Montado por scripts/monta_listas.py. Não edite aqui: mude fontes_listas/. -->

**Análise Preditiva de Negócios (G504)** · Exercícios formativos, **sem nota**. Resolva primeiro e só depois abra o gabarito.

Os dados da Rede Aroeira são sintéticos. As outras empresas são exemplos inventados.

### 1. Que pergunta é esta?
*Encontro 1 · aula 1 · decisão de negócio*

Uma barraca de praia em Fortaleza anotou cinco perguntas. Classifique cada uma em descritiva, diagnóstica, preditiva ou prescritiva.

a) Quantas mesas foram ocupadas em cada domingo de janeiro?  
b) Quantos clientes virão no próximo feriado?  
c) O movimento caiu por causa da chuva ou da obra na avenida?  
d) Quantos garçons devemos chamar para o feriado?  
e) Qual a chance de um pedido demorar mais de 40 minutos?

<details><summary><b>Gabarito comentado</b></summary>

a) **Descritiva:** conta o que já aconteceu.

b) **Preditiva:** estima algo que ainda não se sabe.

c) **Diagnóstica:** procura o motivo.

d) **Prescritiva:** pede uma ação.

e) **Preditiva:** o resultado é uma chance, mas continua sendo uma previsão.

Repare que (d) depende de (b). Primeiro se prevê, depois se decide.

</details>

### 2. Quanto vale prever?
*Encontro 1 · aula 1 · conta à mão*

Uma padaria em Messejana decide à noite quantos bolos fazer. Cada bolo que **sobra** custa R$ 2. Cada bolo que **falta** custa R$ 5.

| | Seg | Ter | Qua | Qui | Sex |
|---|---:|---:|---:|---:|---:|
| Procura | 60 | 75 | 50 | 80 | 65 |
| Previsão | 58 | 78 | 55 | 76 | 66 |

a) Quanto custa a semana se ela sempre fizer 65 bolos?  
b) E se ela fizer a quantidade prevista?  
c) A previsão errou todos os dias. Mesmo assim, valeu a pena?

<details><summary><b>Gabarito comentado</b></summary>

a) 10 + 50 + 30 + 75 + 0 = **R$ 165**.

b) 10 + 6 + 10 + 20 + 2 = **R$ 48**.

c) **Sim.** A economia é de R$ 117 na semana. A previsão não precisa acertar. Precisa errar menos, em dinheiro, que a regra que já existe.

</details>

### 3. Da queixa à pergunta
*Encontro 2 · aula 4 · decisão de negócio*

O dono de uma academia diz: “os alunos estão sumindo”. Escreva uma pergunta analítica com quatro elementos: o que será previsto, a unidade de análise, o prazo e a decisão apoiada.

<details><summary><b>Gabarito comentado</b></summary>

Um exemplo: “Qual é a chance de **cada aluno** **cancelar** **no próximo mês**, para **escolher 30 alunos que o professor vai procurar**?”

Confira a sua:

- **O que será previsto** cabe em uma coluna? “Sumir” precisa virar algo que se mede, como cancelar ou ficar 30 dias sem vir.
- **A unidade** diz o que é uma linha da base?
- **O prazo** tem número?
- **A decisão** é uma ação? “Entender os alunos” não é ação.

</details>

### 4. Linha, alvo e pistas
*Encontro 1 · aula 2 · decisão de negócio*

Uma pousada em Canoa Quebrada quer saber, no momento da reserva, se o hóspede vai faltar sem avisar.

a) O que é uma linha da base?  
b) Qual é o alvo?  
c) Cite três variáveis que já são conhecidas na hora da reserva.  
d) O aprendizado é supervisionado ou não supervisionado? Por quê?

<details><summary><b>Gabarito comentado</b></summary>

a) **Uma reserva**, e não um hóspede: a mesma pessoa pode ter várias.

b) **Faltou sem avisar** (sim ou não).

c) Exemplos: dias entre a reserva e a chegada, forma de pagamento, número de noites, se já se hospedou antes.

d) **Supervisionado**, porque as reservas antigas já mostram quem faltou.

</details>

### 5. Isto já se sabia?
*Encontro 1 · aula 2 · leitura de resultado*

Para a pousada da questão 4, um colega treinou um modelo e acertou 99%. As colunas eram: antecedência da reserva, canal de venda, **valor da multa cobrada**, número de noites e **hora em que o quarto foi liberado**. O que há de errado?

<details><summary><b>Gabarito comentado</b></summary>

É **vazamento de dados**. A multa só é cobrada de quem faltou, e a hora de liberação só existe depois do dia da chegada. No momento da reserva, as duas colunas estão vazias. O modelo não prevê: ele lê a resposta.

Desconfie de resultado bom demais. Pergunte de cada coluna: **no dia da decisão, isto já existe?**

</details>

### 6. A média conta a história inteira?
*Encontro 1 · aula 2 · leitura de resultado*

A base `clientes_rfv.csv` tem 300 clientes da Rede Aroeira. O gasto por ano tem média de R$ 1.886, mediana de R$ 1.665 e máximo de R$ 6.682.

a) Por que a média é maior que a mediana?  
b) Os 30 maiores clientes são 10% da base e somam 29% do gasto. O que isso sugere?  
c) O gerente quer dizer “nosso cliente típico gasta R$ 1.886”. O que você responde?

<details><summary><b>Gabarito comentado</b></summary>

a) Poucos clientes gastam muito e puxam a média para cima. A mediana só olha quem está no meio da fila.

b) Cada um desses clientes gasta quase o triplo da média. Eles merecem um acompanhamento próprio.

c) Prefira a mediana: metade dos clientes gasta até R$ 1.665.

</details>

### 7. Quem sumiu?
*Encontro 1 · aula 2 · decisão de negócio*

Na mesma base, 46 clientes não compram há mais de 180 dias. Destes, 43 faziam seis compras ou mais por ano e, juntos, gastavam R$ 81.770 por ano.

a) Que decisão essa lista apoia?  
b) Podemos dizer que a loja vai **recuperar** R$ 81.770?  
c) Isto já é análise preditiva?

<details><summary><b>Gabarito comentado</b></summary>

a) Quem procurar primeiro em uma campanha de retorno.

b) **Não.** Esse é o gasto do ano que passou. Alguns voltariam sozinhos, e outros não voltam nem com contato. O valor mostra o tamanho do problema, e não o resultado da campanha.

c) **Ainda não.** É uma regra simples aplicada ao passado. Ela é uma ótima referência: um modelo só vale a pena se for melhor que ela.

</details>

### 8. Onde o projeto se perdeu?
*Encontro 2 · aula 3 · decisão de negócio*

Uma distribuidora de alimentos pediu “um modelo de demanda”. A equipe reuniu três anos de vendas, limpou a base, testou seis modelos e apresentou o melhor, com erro de 8%. O gerente de compras perguntou: “isso é melhor do que eu faço hoje?” Ninguém soube responder, e o modelo nunca foi usado.

a) Que fases do CRISP-DM foram feitas?  
b) Em que fase nasceu o erro?  
c) O que deveria ter sido combinado antes?

<details><summary><b>Gabarito comentado</b></summary>

a) Entendimento dos dados, preparação e modelagem.

b) No **entendimento do negócio**. O problema só apareceu na avaliação, quando quase todo o trabalho já estava feito.

c) Qual decisão o modelo apoiaria, quem o usaria e o critério de sucesso: por exemplo, “errar menos que a estimativa atual do gerente, por loja e por semana”.

</details>

### 9. Primeira olhada em uma base
*Encontro 2 · aula 4 · leitura de resultado*

A base `lojas_bruta.csv` tem 123 linhas para 120 lojas. A coluna `fluxo_dia` tem 9 vazios. O maior faturamento é R$ 1.812 mil, e o segundo maior, R$ 356,7 mil.

a) O que pode explicar 123 linhas para 120 lojas? O que você verificaria?  
b) Depois, a nota fiscal mostrou que o maior faturamento era dez vezes menor. Corrigido, a média das lojas passa de R$ 205,8 mil para R$ 192,2 mil. O que isso ensina?  
c) Em que fase do CRISP-DM estamos ao **encontrar** esses problemas? E ao **corrigir**?

<details><summary><b>Gabarito comentado</b></summary>

a) Linhas repetidas por engano, ou lojas medidas em mais de um mês. Verifique se as linhas iguais são iguais em **todas** as colunas. Aqui são, e por isso se trata de repetição.

b) Um único erro de digitação mudou a média em quase R$ 14 mil. Vale olhar o mínimo e o máximo antes de qualquer conta.

c) Encontrar é **entendimento dos dados**; corrigir é **preparação dos dados**. Toda correção precisa de um motivo registrado.

</details>

### 10. Para o projeto: o teste das cinco respostas
*Encontro 2 · aula 4 · projeto (CP1)*

Responda sobre o problema do seu grupo, com uma frase para cada item.

1. Que decisão vai mudar, e quem decide?
2. O que é uma linha da base?
3. Qual é o alvo? Se não houver, o que será observado?
4. Qual é a regra simples que o modelo precisa vencer?
5. Os dados existem, podem ser usados e já são conhecidos no dia da decisão?

<details><summary><b>Gabarito comentado</b></summary>

Não há resposta única. Troque com outro grupo e procure estes sinais de problema:

- a decisão começa com “entender”, “analisar” ou “melhorar”;
- ninguém de fora da universidade usaria a resposta;
- a regra simples não foi citada;
- a base “vai ser conseguida depois”;
- há nome, CPF ou telefone de pessoas nos dados.

Um “não” no item 5 pede outro problema ou outra base. É melhor descobrir agora que na aula 15.

</details>
