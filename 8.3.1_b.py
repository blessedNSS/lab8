import math
def product_generator():
    n = 1
    factorial_one = math.factorial(1)

    current_p = 1 / (n + factorial_one)  # P_1
    while True:
        yield current_p
        n += 1
        current_p = current_p * (1 / (n + factorial_one))

def main():
    try:
        n_limit = int(input("Введіть значення n (кількість множників): "))

        if n_limit < 1:
            print("Помилка: n повинно бути >= 1")
            return

        gen = product_generator()
        result = 0

        print(f"\nОбчислення добутку для n = {n_limit}:")
        for i in range(1, n_limit + 1):
            result = next(gen)
            print(f"P_{i} = {result}")

        print(f"\nКінцевий результат P_{n_limit} = {result}")

    except ValueError:
        print("Помилка: введіть ціле число.")

if __name__ == "__main__":
    main()