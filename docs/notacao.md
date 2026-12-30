# Notação

Símbolos e fórmulas **já usados** nos slides, com o encontro em que aparecem. Material novo deve seguir esta página.

## Regressão (encontros 3 e 4)

| Símbolo | Significado |
|---|---|
| $x$, $y$ | variável explicativa e alvo |
| $\bar x$, $\bar y$ | médias |
| $b_0$, $b_1$ | intercepto e inclinação |
| $\widehat{\text{faturamento}}$ | chapéu = valor previsto |
| $n$, $k$ | número de linhas e de variáveis explicativas |
| resíduo | real − previsto |

$$R^2 = 1-\frac{\text{soma dos resíduos}^2}{\text{variação total}} \qquad R^2_{aj}=1-(1-R^2)\,\frac{n-1}{n-k-1} \qquad \text{VIF}_j=\frac{1}{1-R^2_j}$$

**Medidas de erro**

| Medida | O que é |
|---|---|
| MAE | média dos erros, sem o sinal |
| RMSE | raiz da média dos erros ao quadrado; pesa mais os erros grandes |
| MAPE | erro médio em porcentagem; falha se o real for zero ou quase zero |

## Séries temporais (encontros 4 e 5)

| Símbolo | Significado |
|---|---|
| $\alpha$ | peso do valor mais novo na suavização, de 0 a 1 |
| $r_1$, $r_2$… | autocorrelação com 1, 2… meses de distância |
| $\Delta y_t$ | mudança de um mês para o outro |
| $\phi$, $\theta$ | pesos da parte AR e da parte MA |
| $(p,d,q)(P,D,Q)$ | parte comum e parte sazonal do SARIMA |

$$\text{nova previsão}=\alpha\times\text{valor observado}+(1-\alpha)\times\text{previsão anterior}$$

$$\text{AIC}=\text{desajuste}+2k \qquad \text{BIC}=\text{desajuste}+k\ln(n)$$

## Classificação (encontros 6 e 7)

$$z=b_0+b_1x_1+b_2x_2+\dots \qquad p=\frac{1}{1+e^{-z}}$$

| Sigla | Previsto | Real |
|---|---|---|
| VP | sim | sim |
| FP | sim | não |
| FN | não | sim |
| VN | não | não |

- **Precisão** = VP ÷ (VP + FP): dos que apontei, quantos eram mesmo?
- **Recall** = VP ÷ (VP + FN): dos que eram, quantos achei?

$$F_1=2\times\frac{\text{precisão}\times\text{recall}}{\text{precisão}+\text{recall}} \qquad \text{Gini: } G=1-(p_1^2+p_2^2)$$

## Distâncias e escala (encontros 8 e 9)

| Distância | Entre dois pontos com diferenças de 3 e 4 |
|---|---:|
| Manhattan | 3 + 4 = 7 |
| Euclidiana | $\sqrt{3^2+4^2}=5$ |
| Chebyshev | máximo = 4 |

$$\text{padronização: } z=\frac{x-\text{média}}{\text{desvio}} \qquad \text{normalização: } n=\frac{x-\text{mínimo}}{\text{máximo}-\text{mínimo}}$$

Na normalização, $n$ é o valor transformado, e não o número de linhas.

$$\text{Jaccard}=\frac{\text{itens em comum}}{\text{itens diferentes no total}} \qquad \cos(A,B)=\frac{\text{soma dos produtos}}{\text{comprimento de }A\times\text{comprimento de }B}$$

## Agrupamento e PCA (encontros 9 a 12)

| Símbolo | Significado |
|---|---|
| $K$ | número de grupos |
| $C_k$, $\mu_k$ | grupo $k$ e seu centro |
| $J$ | inércia |
| $a$, $b$ | distância média ao próprio grupo e ao grupo vizinho |
| autovalor | quantidade de variação de um componente |
| carga | peso de cada variável no componente |

$$J=\sum_{k=1}^{K}\sum_{x_i\in C_k}\lVert x_i-\mu_k\rVert^2 \qquad \text{silhueta: } s=\frac{b-a}{\max(a,b)}$$

## Anomalias e associação (encontros 12 e 13)

$$z_{\text{robusto}}=0{,}6745\times\frac{x-\text{mediana}}{\text{MAD}}$$

- **MAD:** mediana das distâncias até a mediana.
- **IQR:** Q3 − Q1. O alerta fica a mais de 1,5 × IQR dos quartis.
- **Suporte** de A e B: parte das cestas com os dois.
- **Confiança** de A → B: parte das cestas com A que também tem B.
- **Lift:** confiança ÷ frequência de B. Igual a 1, não há relação.

## Decisão, monitoramento e justiça (encontros 14, 16 e 17)

$$\text{valor esperado}=\text{soma de (chance}\times\text{ganho)}-\text{custo} \qquad p>\frac{\text{custo}}{\text{eficácia}\times\text{valor}}$$

$$\text{PSI}=\text{soma de }(\text{agora}-\text{antes})\times\ln\frac{\text{agora}}{\text{antes}} \qquad \text{razão}=\frac{\text{taxa do grupo menos favorecido}}{\text{taxa do grupo mais favorecido}}$$

## Palavras que não são sinônimas

| Não confunda | Diferença |
|---|---|
| prever, explicar e causar | um bom palpite não diz o motivo, e o motivo aparente pode não ser a causa |
| métrica melhor e decisão melhor | o modelo mais exato pode custar mais caro |
| alerta e acusação | a anomalia pede investigação, e não punição |
| eficácia e acerto | eficácia é da **ação** (a oferta convence?); acerto é do **modelo** |
