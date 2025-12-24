
import numpy as np
import matplotlib.pyplot as plt

# Función y derivada
f = np.sin
df = np.cos

# Dominio
x = np.linspace(-0.5, 2*np.pi, 500)

# Puntos de tangencia: (valor, etiqueta, color)
points = [
    (0, "0", "red"),
    (np.pi/4, "π/4", "green"),
    (np.pi/2, "π/2", "blue"),
    (np.pi, "π", "magenta"),
    (3*np.pi/2, "3π/2", "cyan")
]

plt.figure(figsize=(10, 5))

# Función seno
plt.plot(x, f(x), color="black", linewidth=2, label="f(x) = sin(x)")

# Rectas tangentes
for p, label, color in points:
    m = df(p)
    xt = np.linspace(p - 1, p + 1, 100)
    yt = m * (xt - p) + f(p)

    plt.plot(xt, yt, color=color, linewidth=2,
             label=f"Tangente en x = {label}")
    plt.scatter(p, f(p), color=color, s=60)

# Ajustes
plt.title("Rectas tangentes a f(x) = sin(x)")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.xlim(-0.5, 2*np.pi)
plt.ylim(-np.pi/3, np.pi/2)
plt.grid(True)
plt.legend()
plt.show()
