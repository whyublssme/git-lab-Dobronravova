"""Лабораторная работа №4: вычисления с модулем math."""

import math

X = 37.15
Y = -12.55
U = 20.12


def calculate(x: float, y: float, u: float) -> tuple:
    """Вычислить значения a и b по исходным данным лабораторной."""
    a = x ** (1 / 3) + (abs(y) ** (1 / 4) ** (1 / 3))
    b = abs(y) ** 0.5 * math.exp(-(y + u / 2))
    return a, b


def main() -> None:
    a, b = calculate(X, Y, U)
    print(a, b)


if __name__ == "__main__":
    main()
