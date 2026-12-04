# physics-to-data-lab
Experimentos simples de Física analisados com Python.

Experimento: medindo g com um pêndulo simples
Pergunta: que valor de g as medidas de comprimento e período de um pêndulo indicam, e com que incerteza?

Resultado: g = 9,78 ± 0.05 m/s². Valor de referência: cerca de 9,8 m/s².

[Ajuste linear de T² contra L](ajuste_pendulo.png)

**Método**
Para pequenas oscilações, o período do pêndulo é T = 2π√(L/g).
Elevando ao quadrado: T² = (4π²/g)·L, uma reta que passa pela origem.
Ajuste de T² contra L por mínimos quadrados (numpy.polyfit). A inclinação a dá g = 4π²/a.
A incerteza de g vem da incerteza da inclinação: σg/g = σa/a.
Dados
pendulo.csv: 7 medidas de comprimento (m) e período (s). São dados de treino para este exercício.

**Como reproduzir (Windows)**
git clone https://github.com/LuisFelipeTPereira/physics-to-data-lab.git
cd physics-to-data-lab
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook ajuste_pendulo.ipynb

**Limitações**
Dados de treino, não medidas reais.
O modelo vale só para pequenas amplitudes (aproximação sen θ ≈ θ).
O intercepto do ajuste deveria ser zero. Um valor muito diferente indica erro sistemático na medida de L.
Próximos passos
Repetir com medidas reais, incluindo a incerteza de cada medida.