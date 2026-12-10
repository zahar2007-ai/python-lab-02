if __name__ == "__main__":
    n = int(input("Размер таблицы (от 1 до 10): "))

    print(f"Таблица умножения от 1 до {n}:")
    for row in range(1, n + 1):
        for column in range(1, n + 1):
            product = row * column
            print(f"{product:4d}", end="")
        print()
