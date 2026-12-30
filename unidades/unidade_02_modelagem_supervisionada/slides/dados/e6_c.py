from sklearn.metrics import confusion_matrix, precision_score, recall_score, accuracy_score
prob = logit.predict_proba(Xte)[:, 1]                # chance estimada de não pagar
for limiar in [0.5, 0.3, 0.2]:
    classe = (prob >= limiar).astype(int)
    vn, fp, fn, vp = confusion_matrix(yte, classe).ravel().tolist()
    print(f"{limiar}: VP={vp} FN={fn} FP={fp} VN={vn} | acuracia={accuracy_score(yte, classe):.2f}",
          f"precisao={precision_score(yte, classe):.2f} recall={recall_score(yte, classe):.2f}")
