import random
import matplotlib.pyplot as plt
import numpy as np


def f(x):
    """Function for integration."""
    return x ** 2


def monte_carlo_integral(a, b, experiments=100000):
    """Calculate integral by Monte Carlo method."""
    total = 0
    for _ in range(experiments):
        x = random.uniform(a, b)
        total += f(x)
    return (b - a) * total / experiments


def analytic_integral(a, b):
    """Calculate exact integral for x^2."""
    return (b ** 3 - a ** 3) / 3


def draw_plot(a, b):
    """Draw integration area."""
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)
    ix = np.linspace(a, b)
    iy = f(ix)

    fig, ax = plt.subplots()
    ax.plot(x, y, linewidth=2)
    ax.fill_between(ix, iy, alpha=0.3)
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.axvline(x=a, linestyle="--")
    ax.axvline(x=b, linestyle="--")
    ax.set_title(f"Integral of f(x)=x^2 from {a} to {b}")
    plt.grid()
    plt.show()


def main():
    a = 0
    b = 2
    experiments = 100000

    monte_carlo_result = monte_carlo_integral(a, b, experiments)
    analytic_result = analytic_integral(a, b)
    error = abs(analytic_result - monte_carlo_result)

    print("Monte Carlo result:", monte_carlo_result)
    print("Analytic result:", analytic_result)
    print("Error:", error)

    draw_plot(a, b)


if __name__ == "__main__":
    main()
