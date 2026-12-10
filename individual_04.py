import math
import sys


if __name__ == "__main__":
    x = float(input("x (от -1 до 1, радианы): "))
    if not -1 <= x <= 1:
        print("Ошибка: требуется -1 <= x <= 1", file=sys.stderr)
        sys.exit(1)

    eps = 1e-10
    max_terms = 1000
    k = 0
    term = x
    total = term
    terms = 1

    while abs(term) > eps:
        if terms >= max_terms:
            print("Превышен предел числа членов ряда", file=sys.stderr)
            sys.exit(1)
        term *= -x * x / ((2 * k + 2) * (2 * k + 3))
        k += 1
        terms += 1
        total += term

    direct_terms = []
    for index in range(50):
        direct_terms.append((-1) ** index * x ** (2 * index + 1)
                            / math.factorial(2 * index + 1))
    reference = math.fsum(direct_terms)
    library_value = math.sin(x)

    print(f"sin({x}) = {total:.10f}")
    print(f"Членов ряда: {terms}")
    print(f"Оценка остатка ряда: {abs(term):.3e}")
    print(f"Прямая сумма 50 членов: {reference:.12f}")
    print(f"Расхождение с прямой суммой: {abs(total - reference):.3e}")
    print(f"math.sin: {library_value:.12f}")
    print(f"Расхождение с math.sin: {abs(total - library_value):.3e}")
