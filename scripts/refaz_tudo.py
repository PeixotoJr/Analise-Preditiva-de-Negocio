"""Refaz, do zero e na ordem certa, bases, códigos, gráficos, laboratórios, notebooks e listas. Na raiz: python scripts/refaz_tudo.py
Cria as pastas que faltarem. Não compila os slides (use scripts/compilar.sh)."""
import os, pathlib, subprocess, sys, time
UNIDADES = ["unidade_01_crisp_dm", "unidade_02_modelagem_supervisionada", "unidade_03_aprendizado_nao_supervisionado", "unidade_04_estrategia_implementacao"]
for p in ["datasets", "listas", "fontes_lab/dados", "build"] + [f"unidades/{u}/slides/dados" for u in UNIDADES]: pathlib.Path(p).mkdir(parents=True, exist_ok=True)
AMBIENTE = {**os.environ, "SOURCE_DATE_EPOCH": "1798588800"}   # data fixa nos PDFs do matplotlib: refazer dá o mesmo arquivo
ETAPAS = ["gera_bases_unidade02", "gera_aula18", "gera_bases_unidade03", "gera_bases_unidade04",          # 1. bases
          "gera_encontro01", "executa_codigos", "gera_graficos_unidade02", "gera_graficos_unidade03", "gera_graficos_unidade04",   # 2. slides
          "gera_dados_labs_unidade02", "gera_dados_labs_unidade02b", "gera_dados_labs_unidade03", "gera_dados_labs_unidade03b", "gera_dados_labs_unidade04",    # 3. dados dos laboratórios
          "monta_laboratorios", "monta_notebooks", "monta_listas"]                                                         # 4. arquivos finais
for e in ETAPAS:
    t = time.time(); r = subprocess.run([sys.executable, f"scripts/{e}.py"], capture_output=True, text=True, env=AMBIENTE)
    print(f"{'ok' if r.returncode == 0 else 'ERRO':5s}{time.time() - t:5.0f} s  {e}", flush=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
