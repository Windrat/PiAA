import numpy as np
from matrix_utils import generate_file_input

INF = float('inf')

def _mst_prim(vertices, dist):
    if len(vertices) <= 1:
        return 0


    key = {v: INF for v in vertices}
    key[vertices[0]] = 0
    in_tree = set()
    remaining = set(vertices)
    total = 0

    s = vertices[0]
    for v in vertices[1:]:
        edge_w = min(dist[s][v], dist[v][s])
        if edge_w < key[v]:
            key[v] = edge_w

    while remaining:
        u = min(remaining, key=lambda v: key[v])
        
        if key[u] == INF:
            print(f"Вершина {u} изолирована! Связать остов невозможно.")
            return INF
            
        total += key[u]
        in_tree.add(u)
        remaining.remove(u)
        
        for v in remaining:
            edge_w = min(dist[u][v], dist[v][u])
            if edge_w < key[v]:
                key[v] = edge_w
                
    print(f"Мод для вершин: {vertices}. Нижняя оценка стоимости остатка - {total}")
    return total

def _lower_bound(current, unvisited, start, dist):
    if not unvisited:
        print(f"Все города посещены. Цена возврата в старт ({current} -> {start}): {dist[current][start]}")
        return dist[current][start]
        
    vertices = list(set(unvisited) | {current, start})
    return _mst_prim(vertices, dist)

def alsh2(matrix, start=0):
    n = len(matrix)

    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if matrix[i][j] != 0 and matrix[i][j] != INF:
                dist[i][j] = matrix[i][j]

    print("\nМатрица dist")
    for row in dist:
        print(" ".join(f"{x:>6}" if x != INF else "   INF" for x in row))

    path = [start]
    current = start
    total_cost = 0
    unvisited = list(range(n))
    unvisited.remove(start)
    
    print(f"\nСтарт {start}. Непосещённые города - {unvisited}")

    step = 1
    while unvisited:
        print(f"\n\nТекущий город - {current}")
        best_v = -1
        best_score = INF

        for v in unvisited:
            
            if dist[current][v] == INF:
                print(f"\nПерехода {current} -> {v} нет")
                continue
                
            print(f"\nПереход {current} -> {v} = {dist[current][v]}")
            remaining = [x for x in unvisited if x != v]
            
            lb = _lower_bound(v, remaining, start, dist)
            
            if lb == INF and remaining:
                print(f"Из {v} нельзя пройти все вершины -> пропускаем")
                continue
                
            score = dist[current][v] + lb
            
            if score < best_score:
                print(f"Самый выгодный шаг в {v}, стоимость {best_score} -> {score}")
                best_score = score
                best_v = v


        if best_v == -1:
            return None, INF

        print(f"\nШаг -> {best_v} стоимость ребра: {dist[current][best_v]}")
        total_cost += dist[current][best_v]
        current = best_v
        unvisited.remove(best_v)
        path.append(best_v)
        
        print(f"Текущий собранный маршрут: {' -> '.join(map(str, path))}")
        print(f"Текущая накопленная стоимость: {total_cost}")
        print(f"Осталось посетить города: {unvisited}")
        step += 1

    
    if dist[current][start] == INF:
        print(f"Нет ребра возврата из {current} в {start}!")
        return None, INF

    print(f"\nСтоимость финишного ребра {current} -> {start} = {dist[current][start]}")
    total_cost += dist[current][start]
    path.append(start)
    
    return path, total_cost

def matr_from_input(n):
    matrix = []
    for _ in range(n):
        row = list(map(int, input().split()))
        matrix.append(row)
    return np.array(matrix)

if __name__ == "__main__":
    print("=== Решение задачи коммивояжёра: Приближённый алгоритм (АЛШ-2) ===")
    print("1. Загрузить матрицу из файла")
    print("2. Ввести матрицу вручную (stdin)")
    choice = input("Выберите действие (1-2): ")

    matrix = None
    if choice == '1':
        matrix = generate_file_input() 
    elif choice == '2':
        n = int(input("Введите количество городов (n): "))
        print(f"Введите матрицу {n}x{n} построчно (через пробел):")
        matrix = matr_from_input(n)
    else:
        print("Неверный выбор.")

    path, cost = alsh2(matrix, start=0)
    if path is None or cost == INF:
        print("no path")
    else:
        print(f"Минимальная стоимость: {cost}")
        print(f"{' -> '.join(map(str, path))}")