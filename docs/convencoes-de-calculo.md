# Convenções de cálculo

Dois cálculos corretos podem dar números diferentes. Antes de procurar um erro, veja se a diferença está nesta página.

Os valores abaixo vêm de `python scripts/exemplos_convencoes.py`.

## 1. Desvio-padrão: dividir por n ou por n − 1

Valores: 10, 12, 11, 13, 12 e 40.

| Quem calcula | Divide por | Desvio | Z do valor 40 |
|---|---|---:|---:|
| `pandas` (`.std()`) e slides | n − 1 | 11,6 | 2,03 |
| `numpy` (`np.std`) e `StandardScaler` | n | 10,6 | 2,23 |

Com muitos dados, a diferença some. Com poucos, ela pode mudar uma decisão: se o alerta fosse em 2,1, só o segundo cálculo avisaria.

## 2. Quartis

Há várias regras para achar o quartil de uma lista pequena. O material usa a do `pandas`, que calcula um ponto intermediário entre dois valores. Para a mesma lista, Q1 = 11,25 e Q3 = 12,75.

## 3. PCA: soma dos autovalores

São 8 variáveis padronizadas, e a soma dos autovalores deveria ser 8. O Python mostra **8,04**, porque `StandardScaler` divide por n (184) e `PCA`, por n − 1 (183). A **porcentagem** de variância explicada não muda: 45%, 79% e 91% com um, dois e três componentes.

## 4. PCA: sinal dos componentes

O sinal é arbitrário. Outra versão do programa pode devolver todas as cargas trocadas, e o resultado é o mesmo, visto no espelho. No material, o componente é orientado para que "mais" signifique "mais": se a soma das cargas for negativa, tudo é multiplicado por −1.

## 5. PCA: nota do município M061

| Cálculo | Nota |
|---|---:|
| À mão, com cargas e valores de duas casas | 5,76 |
| Python, sem arredondar | 5,75 |
| Python, com uma casa | 5,7 |

O valor exato é 5,7498. Por isso, com uma casa, aparece 5,7, e não 5,8.

## 6. Regressão logística: com ou sem penalização

O scikit-learn encolhe os coeficientes por padrão. No **crediário** (encontro 6, H06 e N11), essa penalização foi desligada com `C=1e6`, para que os coeficientes possam ser lidos. Nos demais encontros, vale o padrão, com as variáveis padronizadas.

No teste do crediário, com limiar de 0,50:

| Ajuste | Maus pagadores achados | Bons clientes recusados |
|---|---:|---:|
| Sem penalização | 11 | 8 |
| Padrão do scikit-learn | 11 | 7 |

Um cliente muda de lado.

## 7. AUC na validação cruzada

Árvore de profundidade 4, na base de cancelamento, com cinco partes:

| Cálculo | AUC |
|---|---:|
| Juntar as previsões das cinco partes e calcular uma AUC (encontro 7, H08 e N14) | 0,74 |
| Calcular uma AUC por parte e tirar a média | 0,73 |

Os dois são usados. O importante é comparar modelos com o **mesmo** cálculo.

## 8. Limiar: pela conta ou pelo pico

No encontro 14, o limiar de 0,222 sai da conta: custo ÷ (eficácia × valor) = 20 ÷ 90. Também dá para testar muitos limiares e ficar com o que deu mais dinheiro no teste. Esse pico depende da sorte daquela amostra. Prefira a conta.

## 9. Ponto e vírgula

Código e arquivos CSV usam **ponto** decimal. Slides, laboratórios e textos usam **vírgula**. No Excel em português, importe o CSV informando que o decimal é o ponto.

## 10. SARIMA: o processador do computador

O ajuste do SARIMA procura os melhores parâmetros aos poucos e para quando quase não há mais ganho. Com só 60 meses, vários conjuntos de parâmetros são quase tão bons quanto o melhor. Por isso, computadores com processadores diferentes podem parar em pontos um pouco diferentes.

| Computador | MAE do SARIMA com campanha, em 2026 (encontro 5 e N10) |
|---|---|
| O que gerou os slides | 19,4 |
| Outro processador, simulado | 18,3 |

No Colab, o número pode não ser igual ao do slide. A conclusão é a mesma: o modelo com campanha erra menos que o modelo sem ela (26,9). Os testes aceitam pequenas diferenças nesses números.
