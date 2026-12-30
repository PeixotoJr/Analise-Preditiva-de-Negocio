print("Leite aparece em", f"{cestas['leite'].mean():.0%}", "das cestas")
com_leite = um[um["regra"].str.endswith("leite")].sort_values("confidence", ascending=False)
print(com_leite[cols].head(4).round(2).to_string(index=False))
