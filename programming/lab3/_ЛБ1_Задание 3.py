"""Лабораторная работа №3: вычисления с модулем math."""

import math


def calculate(x: float) -> tuple:
    """Вычислить значения b, a и y для заданного x."""
    p = 1
    b = math.sin(p**2 + x**3)
    a = math.exp(abs(x) ** 0.5)
    y = a**3 / b**2
    return b, a, y


def main() -> None:
    x = float(input())
    b, a, y = calculate(x)
    print(b, a, y)


if __name__ == "__main__":
    main()
