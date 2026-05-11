import math

def taylor_sin_generator(x):
    n = 0
    current_term = x
    total_sum = 0
    while True:
        total_sum += current_term
        yield total_sum, current_term
        n += 1
        current_term *= (-x ** 2) / ((2 * n) * (2 * n + 1))

def main():
    try:
        print("Виберіть одиниці вимірювання:")
        print("1. Радіани")
        print("2. Градуси")
        choice = input("Ваш вибір (1 або 2): ")

        val = float(input("Введіть значення x: "))

        if choice == "2":
            x_val = math.radians(val)
        else:
            x_val = val

        epsilon = float(input("Введіть точність epsilon (напр. 0.0001): "))

        if epsilon <= 0:
            print("Точність повинна бути > 0")
            return

        gen = taylor_sin_generator(x_val)

        iteration = 0
        while True:
            iteration += 1
            current_sin, last_term = next(gen)
            if abs(last_term) < epsilon:
                break

        math_sin = math.sin(x_val)
        print("-" * 45)
        print(f"Результат (ряд Тейлора): {current_sin:.10f}")
        print(f"Результат (math.sin):    {math_sin:.10f}")
        print(f"Різниця:                {abs(current_sin - math_sin):.10e}")
        print(f"Кількість ітерацій:     {iteration}")

    except ValueError:
        print("Помилка: введіть числові значення.")

if __name__ == "__main__":
    main()