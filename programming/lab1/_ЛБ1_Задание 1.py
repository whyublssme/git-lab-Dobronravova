"""Лабораторная работа №1: вычисление арифметического выражения."""


def calculate(n: float, y: float) -> float:
    """Вычислить значение выражения n * (y + 3.5) + sqrt(y)."""
    return n * (y + 3.5) + y ** 0.5


def main() -> None:
    n = float(input())
    y = float(input())
    print(calculate(n, y))


if __name__ == "__main__":
    main()
