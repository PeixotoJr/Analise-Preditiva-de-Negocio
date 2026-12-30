# Publicar no GitHub

Faça uma vez. Leva cerca de 15 minutos, mais o tempo das conferências automáticas.

## 1. Criar o repositório

1. Entre em [github.com/new](https://github.com/new).
2. Nome: `Analise-Preditiva-de-Negocio`. Visibilidade: **Private**, por enquanto.
3. **Não** marque README, `.gitignore` nem licença: eles já existem aqui.

## 2. Informar o endereço

O endereço `PeixotoJr/Analise-Preditiva-de-Negocio` já está informado. Se o repositório mudar de nome, rode na pasta dele:

```bash
pip install -r requirements-dev.txt
python scripts/configura_repositorio.py PeixotoJr/Analise-Preditiva-de-Negocio
python scripts/classifica_arquivos.py
```

O segundo comando põe o botão "Abrir no Colab" nos 27 notebooks. O terceiro precisa mostrar **zero** arquivos proibidos.

## 3. Enviar

```bash
git init -b main
git add .
git status
git commit -m "Material da disciplina Análise Preditiva de Negócios"
git remote add origin https://github.com/PeixotoJr/Analise-Preditiva-de-Negocio.git
git push -u origin main
```

Leia a lista do `git status` antes do `commit`. O que entra no histórico continua lá, mesmo depois de apagado.

## 4. Conferir ainda em particular

Na aba **Actions**, abra a execução "Publicar o portal". As quatro conferências devem ficar verdes. A última etapa, **publicar**, pode falhar enquanto o repositório for particular ou o Pages estiver desligado. Isso é esperado.

## 5. Tornar público

1. Em **Settings > General > Danger Zone**, mude a visibilidade para **Public**.
2. Em **Settings > Pages**, em **Source**, escolha **GitHub Actions**.
3. Na aba **Actions**, abra "Publicar o portal" e clique em **Run workflow**.

O endereço do portal aparece no fim da execução e em **Settings > Pages**.

## 6. Conferir no ar

- [ ] O portal abre, no computador e no celular.
- [ ] O botão "Abrir no Colab" do N02 abre o notebook, e a base carrega sozinha.
- [ ] No N31, reinicie a sessão e reabra o arquivo salvo, como o texto pede.
- [ ] O N10 (Prophet) e o N26 (mlxtend) rodam no Colab.

## 7. Proteger a versão publicada

Em **Settings > Rules > Rulesets**, crie uma regra para a `main` que exija *pull request* e estas conferências: `testes`, `navegador` e `conferir`. Não exija `compilar`: ela só roda quando um slide muda, e a regra ficaria esperando para sempre.

## O que roda sozinho

| Fluxo | Quando | O que faz |
|---|---|---|
| Python | A cada *pull request* | Código, números dos slides, notebooks e listas |
| Slides | Quando um slide muda | Compila os 18 encontros |
| Laboratórios e portal | A cada *pull request* | Navegador, celular, links e acessibilidade |
| Segurança da publicação | A cada *pull request* | Arquivos proibidos, inclusive no histórico |
| Publicar o portal | A cada mudança na `main` | Roda os quatro e só então publica |

## Se um dado pessoal for publicado

1. Torne o repositório **particular** na hora.
2. Não basta apagar o arquivo: ele continua no histórico e pode ter sido copiado.
3. Avise o responsável pela proteção de dados da universidade e as pessoas afetadas.
4. Peça ajuda para limpar o histórico antes de publicar de novo.
