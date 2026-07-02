import numpy as np
import matplotlib.pyplot as plt

# Parâmetros Físicos
V = 22300  # Verdet constant (rad/(T*m))

# Cálculo do k_magnetic para linearidade (200A de amplitude total)
delta_I = 200 
k_magnetic = np.pi / (4 * V * delta_I)

# Cálculo do Bias para centrar em 200A
bias = 2 * V * k_magnetic * 200

# Faixa de simulação expandida (0 a 800A) para ver o comportamento fora da linearidade
currents = np.linspace(0, 800, 1600) 

# Cálculo
theta = V * k_magnetic * currents
S = np.sin(2 * theta - bias)

# Plotagem
plt.figure(figsize=(12, 6))
plt.plot(currents, S, label='S = sin(2θ - bias)', color='blue', linewidth=2)

# Destacando a Região de Operação Linear (100A a 300A)
plt.axvspan(100, 300, color='yellow', alpha=0.3, label='Linear Operating Range (100-300A)')

# Destacando o ponto central e eixos
plt.axvline(200, color='red', linestyle='--', label='Centered at 200A')
plt.axhline(0, color='gray', linestyle=':', alpha=0.5)

# Detalhes do gráfico
plt.title('Current Sensor: Linear Operation Highlight')
plt.xlabel('Current (A)')
plt.ylabel('Normalized Signal (S)')
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()