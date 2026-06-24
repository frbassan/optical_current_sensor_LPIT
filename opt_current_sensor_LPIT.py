import numpy as np
import matplotlib.pyplot as plt

# Close figures
plt.close()

# Parâmetros da simulação
f_signal = 50.0   # Frequência da rede elétrica (Hz)
f_vib = 10.0       # Frequência de perturbação/vibração (ex: vento no cabo) (Hz)
duration = 0.5   # Duração do sinal plotado (segundos)
fs = 50000.0       # Taxa de amostragem (Hz)
t = np.linspace(0, duration, int(duration * fs), endpoint=False)

# 1. Corrente a ser medida (Sinal senoidal, ex: 100 A de pico)
I_max = 100.0  
I_sig = I_max * np.sin(2 * np.pi * f_signal * t)

# Ângulo de rotação de Faraday (proporcional à corrente)
V = 0.2  # Constante/fator de escala para demonstração
theta_F = V * (I_sig / I_max)

# 2. Saídas X e Y ideais (sem perturbação de polarização ou atenuação)
I0 = 1.0
T_ideal = 1.0
Ix_ideal = 0.5 * I0 * T_ideal * (1 + np.sin(2 * theta_F))
Iy_ideal = 0.5 * I0 * T_ideal * (1 - np.sin(2 * theta_F))

# 3. Saídas X e Y afetadas pela polarização (ruído mecânico e/ou atenuação no enlace)
# Adicionamos uma variação temporal senoidal A_t para simular o distúrbio
A_t = 1.0 + 0.3 * np.sin(2 * np.pi * f_vib * t)
Ix_dist = 0.5 * I0 * A_t * (1 + np.sin(2 * theta_F))
Iy_dist = 0.5 * I0 * A_t * (1 - np.sin(2 * theta_F))

# 4. Resultado da medida (Normalização: Diferença sobre a Soma)
S_dist = (Ix_dist - Iy_dist) / (Ix_dist + Iy_dist)
S_ideal = (Ix_ideal - Iy_ideal) / (Ix_ideal + Iy_ideal)

# Plotagem dos resultados
fig, axs = plt.subplots(4, 1, figsize=(10, 10), sharex=True)

axs[0].plot(t * 1000, I_sig, color='b', linewidth=2)
axs[0].set_title("1. Corrente a ser medida $I(t)$")
axs[0].set_ylabel("Corrente (A)")
axs[0].grid(True)

axs[1].plot(t * 1000, Ix_ideal, label='$I_x$ (Ideal)', color='g')
axs[1].plot(t * 1000, Iy_ideal, label='$I_y$ (Ideal)', color='orange', linestyle='--')
axs[1].set_title("2. Saídas Ópticas $I_x$ e $I_y$ (Sem perturbação)")
axs[1].set_ylabel("Intensidade (a.u.)")
axs[1].legend(loc='upper right')
axs[1].grid(True)

axs[2].plot(t * 1000, Ix_dist, label='$I_x$ (Perturbado)', color='teal')
axs[2].plot(t * 1000, Iy_dist, label='$I_y$ (Perturbado)', color='red', linestyle='--')
axs[2].set_title("3. Saídas Ópticas $I_x$ e $I_y$ (Afetadas por vibração/perturbação)")
axs[2].set_ylabel("Intensidade (a.u.)")
axs[2].legend(loc='upper right')
axs[2].grid(True)

axs[3].plot(t * 1000, S_dist, color='purple', label='Medida Compensada', linewidth=2)
axs[3].plot(t * 1000, S_ideal, color='black', linestyle=':', label='Medida Ideal', linewidth=1.5)
axs[3].set_title("4. Resultado da Medição (Diferença sobre a Soma Normalizada)")
axs[3].set_ylabel("Sinal Normalizado")
axs[3].set_xlabel("Tempo (ms)")
axs[3].legend(loc='upper right')
axs[3].grid(True)

plt.tight_layout()
plt.show()
#plt.savefig("sensor_current_simulation.png", dpi=300)