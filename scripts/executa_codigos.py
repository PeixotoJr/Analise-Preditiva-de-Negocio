"""Executa, em ordem, os códigos que aparecem nos slides e grava código e saída em slides/dados.
Uso na raiz: python scripts/executa_codigos.py [e3 e9 ...]"""
import contextlib, io, os, re, sys, warnings
os.environ.setdefault("MPLBACKEND", "Agg")
warnings.filterwarnings("ignore")
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTAS = {"02": "unidade_02_modelagem_supervisionada", "03": "unidade_03_aprendizado_nao_supervisionado",
          "04": "unidade_04_estrategia_implementacao"}

def celulas(unidade="02"):
    partes = re.split(r"^# %% (\w+)\n", open(f"{RAIZ}/scripts/codigos_unidade{unidade}.py", encoding="utf-8").read(), flags=re.M)
    return {n: c.strip("\n") + "\n" for n, c in zip(partes[1::2], partes[2::2])}

if __name__ == "__main__":
    os.chdir(RAIZ + "/datasets"); ambiente = {}
    for unidade, pasta in PASTAS.items():
        if not os.path.exists(f"{RAIZ}/scripts/codigos_unidade{unidade}.py"): continue
        saida = f"{RAIZ}/unidades/{pasta}/slides/dados"; os.makedirs(saida, exist_ok=True)
        for nome, codigo in celulas(unidade).items():
            enc = nome.split("_")[0]
            if len(sys.argv) > 1 and enc not in sys.argv[1:]: continue
            tela = io.StringIO()
            with contextlib.redirect_stdout(tela): exec(compile(codigo, nome, "exec"), ambiente.setdefault(enc, {}))
            open(f"{saida}/{nome}.py", "w", encoding="utf-8").write(codigo)
            open(f"{saida}/{nome}.txt", "w", encoding="utf-8").write(tela.getvalue())
            print("==", nome); print(tela.getvalue())
