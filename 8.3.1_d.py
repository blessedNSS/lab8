def sequence_sum_generator():
    k = 1
    a_prev2 = 0
    a_prev1 = 1

    current_s = (2 ** 1) * a_prev2
    yield current_s

    k = 2
    current_s += (2 ** 2) * a_prev1
    yield current_s

    while True:
        k += 1
        a_k = a_prev1 + k * a_prev2
        current_s += (2 ** k) * a_k
        yield current_s

        a_prev2 = a_prev1
        a_prev1 = a_k

def main():
    try:
        n = int(input("Введіть n: "))
        if n < 1:
            return

        gen = sequence_sum_generator()
        result = 0

        for i in range(1, n + 1):
            result = next(gen)
            print(f"S_{i} = {result}")

        print(f"Результат: {result}")

    except ValueError:
        pass

if __name__ == "__main__":
    main()