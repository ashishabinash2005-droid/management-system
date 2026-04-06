import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2 * np.pi, 1000)
y = np.sin(x)

plt.figure(figsize=(8, 5))
plt.plot(x, y, label='y = sin(x)', color='blue', marker='o', markevery=50)

plt.title('Graph of y = sin(x)')
plt.xlabel('X-axis (radians)')
plt.ylabel('Y-axis')
plt.legend()
plt.grid(True)

plt.xticks(
    [0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi],
    ['0', 'π/2', 'π', '3π/2', '2π']
)

plt.tight_layout()
plt.show()
