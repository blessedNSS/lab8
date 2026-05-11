def sequence_generator(x):
    k = 1
    current_x = float(x)
    while True:
        yield current_x
        k += 1
        current_x = current_x * (x * (k - 1) / k)


def main():
    try:
        x_val = float(input("Введіть значення x: "))
        target_k = int(input("Введіть номер члена послідовності k (k >= 1): "))

        if target_k < 1:
            print("Помилка: k повинно бути >= 1")
            return

        gen = sequence_generator(x_val)
        result = None

        print(f"\nГенерування послідовності до {target_k}-го елемента:")
        for i in range(1, target_k + 1):
            result = next(gen)
            print(f"x_{i} = {result}")

        print(f"\nРезультат: x_{target_k} = {result}")

    except ValueError:
        print("Помилка: введіть числові значення.")


if __name__ == "__main__":
    main()