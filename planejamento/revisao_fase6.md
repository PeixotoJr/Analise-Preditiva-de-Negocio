# Fase 6 – Revisão geral

Data: 30/12/2026. Escopo: 18 encontros em Beamer, 16 laboratórios HTML e 27 notebooks.

## 1. Resultado

| Verificação | Como foi feita | Resultado |
|---|---|---|
| Tudo pode ser refeito do zero | Pasta limpa, só com os arquivos-fonte; bases, códigos, gráficos, laboratórios e notebooks gerados de novo | Resultado igual ao do repositório, depois da correção 1 |
| Slides compilam | 18 encontros, com pdfLaTeX e Biber | Sem erro, referência indefinida ou citação faltando |
| Laboratórios × Python | H01 a H14 abertos no navegador, com os controles alterados; cada resultado comparado com a mesma conta refeita em Python | 313 valores comparados, nenhum diferente |
| Laboratórios sem erro | Os 16 abertos no navegador | Nenhum erro na página |
| Notebooks | Os 27 executados do início ao fim | Nenhum erro |
| Números no texto dos slides | Busca automática dos decimais, milhares e porcentagens que não vêm dos códigos do encontro, seguida de leitura | Os que sobraram são contas feitas à mão, exemplos ou dados de artigos; nenhum erro encontrado |
| Referências entre encontros, aulas, laboratórios, notebooks e checkpoints | Lista automática e leitura | Corretas |
| Texto fora da página ou sobre o rodapé | Medição em todas as páginas e conferência visual das mais apertadas | Quatro slides ajustados |

## 2. O que foi corrigido

| Nº | Onde | Problema | Correção |
|---:|---|---|---|
| 1 | Scripts | Em uma pasta nova, os scripts paravam porque as pastas de dados não existiam | Criado `scripts/refaz_tudo.py`, que cria as pastas e roda tudo na ordem certa |
| 2 | Encontro 10, árvore das lojas | A regra ensinada (cortar no maior salto) levaria a dois grupos, mas o slide usa três | O slide agora diz que o salto sugere dois e que a escolha por três é de negócio |
| 3 | Encontro 14, teste da eficácia | O exemplo com 400 clientes parecia suficiente | Aviso: um teste em cada cinco reprovaria uma oferta que convence 30% (N28) |
| 4 | Encontro 16, piloto | O critério de parar abaixo de 20% não falava do tamanho do piloto | Aviso de que, com poucos clientes, a sorte decide |
| 5 | Encontros 1 e 2 | U1-A, U1-B e N04 não eram citados | Uma linha para cada um |
| 6 | Encontro 17, lei de IA | Faltava a urgência aprovada na Câmara em 16/12/2026 | Situação atualizada; o projeto ainda não é lei |
| 7 | Encontros 10, 12, 14 e 17 | Última caixa encostava no rodapé | Espaços reduzidos |

## 3. Diferenças que parecem erro, mas não são

- **Nota do município M061:** a soma à mão dá 5,76, e o Python, 5,75, por arredondamento. Com uma casa, aparece 5,7, porque o valor exato é 5,7498. O slide explica.
- **Regressão logística do crediário (encontro 6, H06 e N11):** ajustada sem penalização, para os coeficientes serem lidos. Nos demais encontros, usa-se o padrão do scikit-learn. Com o padrão, um cliente muda de lado no limiar de 0,50.
- **AUC da árvore na validação (encontro 7, H08 e N14):** calculada com as cinco partes juntas. A média das cinco dá um valor um pouco diferente: 0,73 no lugar de 0,74, na profundidade 4.

## 4. O que não foi verificado

- Execução no Google Colab e compilação no Overleaf.
- U1-A e U1-B não entram na conferência automática com o Python. Foram abertos sem erro, e os números do U1-A são os do encontro 1.
- As respostas dos notebooks que dependem de alterar o código foram conferidas quando cada um foi criado. Nesta fase, os notebooks rodaram com os valores originais.
- Tempo real de cada bloco em sala.

## 5. Conferir antes de usar em turma

1. Situação do Projeto de Lei nº 2.338/2023, no encontro 17. A votação na Câmara ficou para 2027.
2. Links do roteiro da Atividade Vivencial.
3. Datas dos checkpoints no calendário 2027.1.
4. Número de grupos da turma, que define o tempo de cada apresentação no encontro 18.

## 6. Como repetir

```bash
python scripts/refaz_tudo.py
python scripts/confere_laboratorios.py
python scripts/monta_notebooks.py --testar
bash scripts/compilar.sh unidades/unidade_01_crisp_dm/slides/encontro01_decisao_fundamentos.tex
```
