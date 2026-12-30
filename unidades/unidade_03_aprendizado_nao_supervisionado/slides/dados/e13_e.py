regras = association_rules(frequentes, metric="confidence", min_threshold=0.4)
simples = (regras["antecedents"].str.len() == 1) & (regras["consequents"].str.len() == 1)
um = regras[simples].copy()                          # só regras do tipo "um item -> um item"
um["regra"] = [f"{min(a)} -> {min(b)}" for a, b in zip(um["antecedents"], um["consequents"])]
cols = ["regra", "support", "confidence", "lift"]
fortes = um[cols].round(2).sort_values(["lift", "regra"], ascending=[False, True])
print(fortes.head(9).to_string(index=False))
