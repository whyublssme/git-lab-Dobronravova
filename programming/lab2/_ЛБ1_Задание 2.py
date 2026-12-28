"""Лабораторная работа №2: вычисления с модулем math."""

import math


def calculate(k: float, y: float) -> float:
    """Вычислить значение выражения (ln(k - y) + y^4) / (e^y + 2.355k^2)."""
    a = math.log(k - y) + y**4
    b = math.exp(y) + 2.355 * k**2
    return a / b


def main() -> None:
    k = float(input())
    y = float(input())
    print(calculate(k, y))


if __name__ == "__main__":
    main()
