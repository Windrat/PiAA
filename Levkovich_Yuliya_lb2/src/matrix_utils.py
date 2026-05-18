import random
import numpy as np
from constants import WEIGHT_LOWER_LIMIT, WEIGHT_UPPER_LIMIT, OCCUPANCY, FULL_PATH


def generate_random(n):
    matrix = []
    for _ in range(n):
        row = [random.randint(WEIGHT_LOWER_LIMIT, WEIGHT_UPPER_LIMIT) for _ in range(n)]
        matrix.append(row)
    for i in range(n):
        for j in range(n):
            if i == j:
                matrix[i][j] = 0
    return np.array(matrix)

def generate_random_incomplete(n):
    matrix = [[0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(n):
            if i != j and (i, j) and random.random() > OCCUPANCY:
                weight = random.randint(WEIGHT_LOWER_LIMIT, WEIGHT_UPPER_LIMIT)
                matrix[i][j] = weight
            else:
                matrix[i][j] = 0
    return np.array(matrix)

def generate_file_input():
    matrix = []
    with open(FULL_PATH, 'r') as f:
        n = int(f.readline().strip())
        for line in f:
            line = line.strip()
            if not line:
                continue
            row = list(map(int, line.split()))
            matrix.append(row)
    return np.array(matrix)

def save_matrix(matrix):
    n = len(matrix)
    with open(FULL_PATH, 'w') as f:
        f.write(f"{n}\n")
        for row in matrix:
            f.write(" ".join(str(x) for x in row) + "\n")
    print("Матрица сохранена в файл 'matr.txt'.")

def print_matrix(matrix):
    n = len(matrix)
    header = "      " + "  ".join(f"{j:>7}" for j in range(n))
    print(header)
    for i, row in enumerate(matrix):
        vals = "  ".join(f"{v:>7.1f}" if v != 0 else "      0" for i_v, v in enumerate(row))
        print(f"{i:>3}:  {vals}")


if __name__ == "__main__":
    n = int(input("Введите количество городов n (5 <= n <= 15): "))
    print("1. Полная матрица")
    print("2. Неполная матрица")
    choice = input("Выберите тип матрицы (1-2): ")

    if choice == '1':
        matrix = generate_random(n)
    elif choice == '2':
        matrix = generate_random_incomplete(n)

    print("\nСгенерированная матрица:")
    print_matrix(matrix)

    save_matrix(matrix)