x = np.array([10, 12, 11, 13, 12, 40])
z = (x - x.mean()) / x.std(ddof=1)
q1, q3 = np.percentile(x, [25, 75])
print("Z do 40:", z[-1].round(2), "| limite do IQR:", q3 + 1.5 * (q3 - q1))
