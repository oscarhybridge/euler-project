import numpy as np
import matplotlib.pyplot as plt

# Función diferencial
def f(t, y):
    return y

# Solución exacta
def exact_solution(t):
    return np.exp(t)

# Parámetros
t0 = 0
tf = 1
h = 0.2
y0 = 1

# Inicialización
t_values = np.arange(t0, tf + h, h)
y_euler = [y0]

# Método de Euler
y = y0
for i in range(1, len(t_values)):
    t = t_values[i-1]
    y = y + h * f(t, y)
    y_euler.append(y)

# Solución exacta
t_exact = np.linspace(0, 1, 100)
y_exact = exact_solution(t_exact)

# Mostrar resultados
print("t\tEuler\tExacta")
for t, ye in zip(t_values, y_euler):
    print(f"{t:.1f}\t{ye:.4f}\t{np.exp(t):.4f}")

# Gráfica
plt.plot(t_exact, y_exact, label="Solución exacta", linewidth=2)
plt.plot(t_values, y_euler, 'o--', label="Euler (h=0.2)")
plt.xlabel("t")
plt.ylabel("y(t)")
plt.title("Método de Euler vs Solución Exacta")
plt.legend()
plt.grid()
plt.show()