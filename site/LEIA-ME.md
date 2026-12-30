# Portal da disciplina

`python site/gera_site.py` lê `planejamento/aulas.json` e os arquivos do repositório e grava o portal em `_site/`. Não há páginas escritas à mão.

## Configuração (`config.json`)

| Campo | O que é |
|---|---|
| `repositorio` | `usuario/nome` no GitHub. Preenchido por `scripts/configura_repositorio.py`. Enquanto estiver vazio, não há botão do Colab |
| `endereco` | Endereço do portal. Preenchido pelo mesmo script |
| `licenca` | Texto do rodapé; os nomes das licenças viram links. Se mudar, atualize também `LICENSE.md` |

## Regras

- Links relativos: o portal também abre direto da pasta, sem internet.
- Sem JavaScript, rastreadores, fontes externas ou coleta de dados.
- Só entra o que `scripts/classifica_arquivos.py` considera público.
- O portal não mostra datas. O calendário da turma fica no canal da disciplina.
