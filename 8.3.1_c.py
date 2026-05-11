def determinant_generator():
    d_prev2 = 1
    d_prev1 = 2
    yield d_prev1
    n = 2
    while True:
        d_current = 2 * d_prev1 - 3 * d_prev2
        yield d_current
        d_prev2 = d_prev1
        d_prev1 = d_current
        n += 1

def main():
    try:
        n_order = int(input("Введіть порядок визначника n (n >= 1): "))

        if n_order < 1:
            print("Порядок повинен бути натуральним числом (1, 2, 3...)")
            return

        gen = determinant_generator()
        result = 0

        for i in range(1, n_order + 1):
            result = next(gen)
            print(f"Порядок {i}: Визначник = {result}")

        print(f"Відповідь: Визначник порядку {n_order} дорівнює {result}")

    except ValueError:
        print("Помилка: Введіть ціле число.")

if __name__ == "__main__":
    main()