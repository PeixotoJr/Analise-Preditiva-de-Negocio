pessoas = pd.read_csv("pesquisa_sem_nome.csv")
def sozinhos(d, chaves):                             # quantos são únicos na combinação
    return (d.groupby(chaves, observed=True)["renda"].transform("size") == 1).mean()

pessoas["faixa"] = pd.cut(pessoas["idade"], [17, 39, 59, 80])
pessoas["zona"] = "Zona " + (pessoas["bairro"].str[-2:].astype(int) % 5 + 1).astype(str)
print(f"Bairro + sexo + idade:  {sozinhos(pessoas, ['bairro', 'sexo', 'idade']):.0%} são únicos")
print(f"Bairro + sexo + faixa:  {sozinhos(pessoas, ['bairro', 'sexo', 'faixa']):.0%}")
print(f"Zona   + sexo + faixa:  {sozinhos(pessoas, ['zona', 'sexo', 'faixa']):.0%}")
