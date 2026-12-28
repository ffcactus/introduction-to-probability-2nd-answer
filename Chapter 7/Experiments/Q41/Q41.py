import matplotlib.pyplot as plt
import numpy as np

rho = 0.99
rng = np.random.default_rng(41)
x, y = rng.multivariate_normal([0, 0], [[1, rho], [rho, 1]], 1000).T
u, v = (x + y) / np.sqrt(2), (x - y) / np.sqrt(2)
z, w = u / np.sqrt(1 + rho), v / np.sqrt(1 - rho)

fig, axes = plt.subplots(1, 3, figsize=(12, 4), layout="constrained")
for ax, (h, k, title) in zip(axes, [(x, y, "X, Y"), (u, v, "U, V"), (z, w, "Z, W")]):
    print(title, np.cov(h, k).round(3))
    ax.scatter(h, k, s=6, alpha=0.4)
    ax.set(title=title, aspect="equal", xlim=(-5, 5), ylim=(-5, 5))
plt.show()
