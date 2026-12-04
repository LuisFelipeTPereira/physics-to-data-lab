import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("pendulo.csv")
print(df.head())
print(df.describe())

df["periodo2"] = df["periodo_s"] ** 2

coef, cov = np.polyfit(df["comprimento_m"], df["periodo2"], deg=1, cov=True)
inclinacao, intercepto = coef
erro_inclinacao = np.sqrt(cov[0, 0])

g = 4 * np.pi**2 / inclinacao
erro_g = g * erro_inclinacao / inclinacao
print(f"g = {g:.2f} ± {erro_g:.2f} m/s²")

fig, ax = plt.subplots()
ax.scatter(df["comprimento_m"], df["periodo2"], label="medidas")
x = np.linspace(df["comprimento_m"].min(), df["comprimento_m"].max(), 100)
ax.plot(x, inclinacao * x + intercepto, label="ajuste linear")
ax.set_xlabel("Comprimento L (m)")
ax.set_ylabel("T² (s²)")
ax.legend()
plt.savefig("ajuste_pendulo.png", dpi=150)