import numpy as np
import matplotlib.pyplot as plt

# --- Define the system of equations ---
# We want to find (x, y) where BOTH equations equal zero:
#   f1: x^2 + y^2 - 25 = 0    (circle of radius 5)
#   f2: y - x^2 + 4 = 0        (parabola shifted down)

def f1(x, y):
    return x**2 + y**2 - 25

def f2(x, y):
    return y - x**2 + 4

# Loss function: sum of squared residuals
# When this hits 0, we've solved the system
def loss(x, y):
    return f1(x, y)**2 + f2(x, y)**2

# Gradient of the loss function (partial derivatives)
def gradient(x, y):
    dl_dx = 2 * f1(x, y) * (2 * x) + 2 * f2(x, y) * (-2 * x)
    dl_dy = 2 * f1(x, y) * (2 * y) + 2 * f2(x, y) * (1)
    return np.array([dl_dx, dl_dy])

# --- Gradient Descent ---
def gradient_descent(x0, y0, lr=0.001, steps=5000, tol=1e-10):
    path = [(x0, y0)]
    x, y = x0, y0

    for i in range(steps):
        grad = gradient(x, y)
        x = x - lr * grad[0]
        y = y - lr * grad[1]
        path.append((x, y))

        current_loss = loss(x, y)
        if current_loss < tol:
            print(f"Converged at step {i+1}!")
            break

        if (i + 1) % 500 == 0:
            print(f"Step {i+1:>5d} | Loss: {current_loss:.8f} | x: {x:.4f}, y: {y:.4f}")

    return x, y, path

# --- Run it ---
print("Starting gradient descent...\n")
x_sol, y_sol, path = gradient_descent(x0=1.0, y0=1.0, lr=0.002, steps=10000)

print(f"\nSolution found: x = {x_sol:.6f}, y = {y_sol:.6f}")
print(f"f1(x,y) = {f1(x_sol, y_sol):.8f}  (should be ~0)")
print(f"f2(x,y) = {f2(x_sol, y_sol):.8f}  (should be ~0)")

# --- Plot the results ---
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Left plot: the curves and the solution path
ax1 = axes[0]
t = np.linspace(-6, 6, 500)
# Circle
theta = np.linspace(0, 2 * np.pi, 500)
ax1.plot(5 * np.cos(theta), 5 * np.sin(theta), 'b-', linewidth=2, label='$x^2 + y^2 = 25$')
# Parabola
ax1.plot(t, t**2 - 4, 'r-', linewidth=2, label='$y = x^2 - 4$')
# Gradient descent path
path = np.array(path)
ax1.plot(path[:, 0], path[:, 1], 'k.-', markersize=2, alpha=0.5, label='GD path')
ax1.plot(path[0, 0], path[0, 1], 'go', markersize=10, label='Start')
ax1.plot(path[-1, 0], path[-1, 1], 'r*', markersize=15, label='Solution')
ax1.set_xlim(-7, 7)
ax1.set_ylim(-7, 7)
ax1.set_aspect('equal')
ax1.legend()
ax1.set_title('Polynomial System: Curves & GD Path')
ax1.grid(True, alpha=0.3)

# Right plot: loss over iterations
ax2 = axes[1]
losses = [loss(p[0], p[1]) for p in path]
ax2.plot(losses, 'b-', linewidth=1)
ax2.set_yscale('log')
ax2.set_xlabel('Iteration')
ax2.set_ylabel('Loss (log scale)')
ax2.set_title('Loss Over Time')
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('solution_plot.png', dpi=150)
plt.show()
print("\nPlot saved as solution_plot.png")