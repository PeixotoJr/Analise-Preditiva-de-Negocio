"""Compara dois textos com números. Fora os números, tudo deve ser igual. Nos números, há uma margem declarada."""
import re

NUM = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def diferencas(a, b, relativa=0.0, absoluta=0.0):
    """Lista de diferenças. A margem é uma unidade da última casa mostrada a fração `relativa` ou o valor `absoluta`, o que for maior."""
    ta, tb = " ".join(NUM.sub("#", a).split()), " ".join(NUM.sub("#", b).split())
    if ta != tb:
        return [f"texto diferente: {ta[:200]!r} × {tb[:200]!r}"]
    r = []
    for x, y in zip(NUM.findall(a), NUM.findall(b)):
        if x == y:
            continue
        casas = min(len(n.split(".")[1]) if "." in n and "e" not in n.lower() else 0 for n in (x, y))
        margem = max(1.01 * 10 ** -casas if "." in x or "." in y or relativa else 0, relativa * max(abs(float(x)), abs(float(y))))
        if abs(float(x) - float(y)) > max(margem, absoluta):
            r.append(f"{x} × {y}")
    return r
