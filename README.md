# Método de Euler vs Solución Exacta

## 📌 Problema

Se analiza la ecuación diferencial:

dy/dt = y, con condición inicial y(0) = 1

Esta es una ecuación diferencial separable.

---

## 🧮 Solución Analítica

Separando variables:

(1/y) dy = dt

Integrando:

ln(y) = t + C

Despejando:

y = Ce^t

Aplicando condición inicial:

y(0) = 1 → C = 1

Solución exacta:

y(t) = e^t

---

## 💻 Método Numérico (Euler)

Se aplica el método de Euler con:

- Intervalo: t ∈ [0,1]
- Paso: h = 0.2

Fórmula:

y(n+1) = y(n) + h * f(t, y)

---

## 📊 Resultados

Se comparan los valores obtenidos por:

- Método de Euler
- Solución exacta

También se incluye una gráfica para visualizar el error.

---

## 🚀 Conclusión

El método de Euler aproxima la solución, pero presenta error que depende del tamaño del paso h. La solución exacta permite validar la precisión del método numérico.

---

## ▶️ Cómo ejecutar

```bash
python euler_vs_exact.py