import numpy as np
from matrix_utils import generate_file_input
INF = float('inf')

def dp(matrix):
    n = len(matrix)
    start = 0

    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                dist[i][j] = 0
            elif matrix[i][j] != 0 and matrix[i][j] != INF:
                dist[i][j] = matrix[i][j]

    print("\nМатрица расстояний dist")
    for row in dist:
        print(" ".join(f"{x:>6}" if x != INF else "   INF" for x in row))

    FULL_MASK = (1 << n) - 1
     
    dp_table = [[INF] * n for _ in range(1 << n)]
    parent   = [[-1]  * n for _ in range(1 << n)]

    dp_table[1 << start][start] = 0
    
    for mask in range(1 << n):
        if not (mask & (1 << start)):
            continue
            
        print(f"\n\nМаска: {mask:0{n}b}")
        
        for u in range(n):
            if not (mask & (1 << u)):
                print(f"\nГород {u} в этой маске посещён")
                continue
            if dp_table[mask][u] == INF:
                print(f"\nВ маске нет пути в {u}")
                continue
                
            print(f"\nВершина: {u} (стоимость пути: {dp_table[mask][u]})")
            
            for v in range(n):
                if mask & (1 << v):
                    continue
                if dist[u][v] == INF:
                    continue
                
                new_mask = mask | (1 << v)
                new_cost = dp_table[mask][u] + dist[u][v]
                
                print(f"\nПереход {u} -> {v} Цена ребра: {dist[u][v]}. Стоимость пути: {new_cost}")
                
                if new_cost < dp_table[new_mask][v]:
                    print(f"Обновление стоимости пути в вершину {v} {dp_table[new_mask][v]} -> {new_cost}")
                    print(f"Родитель для {v} = {parent[new_mask][v]} -> {u}")
                    dp_table[new_mask][v] = new_cost
                    parent[new_mask][v] = u


    best_cost = INF
    last = -1
    print("\n")
    for u in range(n):
        if u == start:
            continue
        if dp_table[FULL_MASK][u] == INF:
            # print(f"Вершина {u} недостижима при полном обходе.")
            continue
        if dist[u][start] == INF:
            # print(f"Из финальной вершины {u} нет ребра возврата в старт {start}.")
            continue
            
        total = dp_table[FULL_MASK][u] + dist[u][start]
        print(f"Переход {u} -> {start}: Цена ребра {dist[u][start]}")
        
        if total < best_cost:
            print(f"Обновление стоимости пути в вершину {start} {best_cost} -> {total}")
            best_cost = total
            last = u
            

    if last == -1:
        print("Нет пути, обходящего все города")
        return None, INF

    path = []
    mask = FULL_MASK
    cur = last
    while cur != -1:
        path.append(cur)
        prev = parent[mask][cur]
        # print(f"Маска {mask:0{n}b}: находимся в {cur}. Согласно таблице предков, пришли сюда из {prev}")
        mask ^= (1 << cur)  # "вычеркиваем" текущий город из маски
        cur = prev
        
    path.reverse()
    path.append(start)
    # print(f"Путь развернут в прямом направлении и добавлен стартовый узел.")

    return path, best_cost

def generate_input(n):
    matrix = []
    for _ in range(n):
        row = list(map(int, input().split()))
        matrix.append(row)
    return np.array(matrix)


if __name__ == "__main__":
    print("=== Решение задачи коммивояжёра: Точный метод (ДП) ===")
    print("1. Загрузить матрицу из файла")
    print("2. Ввести матрицу вручную")
    choice = input("Выберите действие (1-2): ")

    matrix = None
    if choice == '1':
        matrix = generate_file_input()
    elif choice == '2':
        n = int(input("Введите количество городов (n): "))
        print(f"Введите матрицу {n}x{n} построчно (через пробел):")
        matrix = generate_input(n)
    else:
        print("Неверный выбор.")

    if matrix is not None:
        path, cost = dp(matrix)
        if path is None or cost == INF:
            print("no path")
        else:
            print(f"Минимальная стоимость: {cost}")
            print(f"Оптимальный путь: {' -> '.join(map(str, path))}")