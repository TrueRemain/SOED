import numpy as np
import random
import itertools

# Глобальные переменные
M = 0
N = 0
Q = 0
X0 = np.zeros(10)
X1 = np.zeros(10)
X1V = 0.0
H = np.zeros((10, 50))
NJ = np.zeros(10, dtype=int)
R = np.zeros(10, dtype=int)
DELTA = 0.0
D = np.zeros((100, 100))
Z = np.zeros((150, 10))
NP = np.zeros(150, dtype=int)

def main():
    global M, N, Q, X0, X1, H, NJ, R, DELTA, D, Z, NP
    
    print("=" * 60)
    print("ПРОГРАММА ПОИСКА ОПТИМАЛЬНОГО ПЛАНА ЭКСПЕРИМЕНТА")
    print("Метод Федорова для D-оптимальности")
    print("=" * 60)
    
    # Запрашиваем только N у пользователя
    N = int(input("Введите N (число точек плана): "))
    
    # Фиксированные параметры
    E = 0.001  # Точность поиска
    M = 3     # Число параметров модели (1, x1, x2)
    Q = 2       # Число факторов
    
    # Уровни факторов
    NJ = [21, 21]  # По 21 уровню для каждого фактора
    H = np.zeros((10, 50))
    H[0, :21] = [-1.0, -0.9, -0.8, -0.7, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]  # Уровни для первого фактора
    H[1, :21] = [-1.0, -0.9, -0.8, -0.7, -0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]  # Уровни для второго фактора
    
    # Генерация начального плана
    print(f"\nГенерация начального плана из {N} точек...")
    Z = generate_initial_plan(N, Q)
    
    # Инициализация переменных алгоритма
    MAXDEL = 0.0
    SP = 0
    SQ = 0
    SUMMA = 0.0
    KTIMER = 1
    NI = 0
    
    # Инициализация массива номеров точек
    for i in range(N):
        NP[i] = i + 1
    
    # Вывод информации о задаче
    print(f"\nПАРАМЕТРЫ ЗАДАЧИ:")
    print(f"  Точность поиска: {E}")
    print(f"  Число факторов: {Q}")
    print(f"  Число параметров модели: {M}")
    print(f"  Число точек плана: {N}")
    
    for L in range(Q):
        NJL = NJ[L]
        print(f"  Уровни {L+1}-го фактора:", end="")
        for K in range(NJL):
            print(f" {H[L, K]:7.4f}", end="")
        print()
    
    # Вычисляем общее число возможных точек
    total_points = 1
    for L in range(Q):
        total_points *= NJ[L]
    print(f"  Всего возможных комбинаций: {total_points}")
    
    print("\nНАЧАЛО РАСЧЕТА...")
    
    # Предварительный расчет
    DETER_info = DET(Z)
    DETER_disp = 1.0 / DETER_info if DETER_info != 0 else float('inf')
    print(f"Начальный определитель информационной матрицы: {DETER_info:.6e}")
    print(f"Начальный определитель дисперсионной матрицы: {DETER_disp:.6e}")
    
    # Основной цикл метода Федорова
    iteration_count = 0
    max_iterations = 50
    
    while iteration_count < max_iterations:
        DETER_info = DET(Z)
        DETER_disp = 1.0 / DETER_info if DETER_info != 0 else float('inf')
        
        print(f"\n--- ИТЕРАЦИЯ {iteration_count} ---")
        print(f"Определитель информационной матрицы: {DETER_info:.6e}")
        print(f"Определитель дисперсионной матрицы: {DETER_disp:.6e}")
        
        MAXDEL = 0.0
        SP = 0
        X1P = np.zeros(10)
        
        # Поиск лучшей замены для каждой точки
        improvements_found = 0
        for I in range(N):
            for L in range(Q):
                X0[L] = Z[I, L]
            
            # Генерируем все возможные комбинации уровней факторов
            levels = []
            for L in range(Q):
                levels.append(H[L, :NJ[L]])
            
            for combination in itertools.product(*levels):
                for L in range(Q):
                    X1[L] = combination[L]
                
                if np.allclose(X1[:Q], X0[:Q], atol=1e-7):
                    continue
                
                point_exists = False
                for I1 in range(N):
                    if I1 == I:
                        continue
                    if np.allclose(X1[:Q], Z[I1, :Q], atol=1e-7):
                        point_exists = True
                        break
                
                if point_exists:
                    continue
                
                FED()
                
                if DELTA > MAXDEL:
                    X1P = X1.copy()
                    MAXDEL = DELTA
                    SP = I + 1
                    improvements_found += 1
        
        print(f"Найдено возможных улучшений: {improvements_found}")
        
        # Замена точки
        if MAXDEL > E and SP > 0:
            for L in range(Q):
                Z[SP-1, L] = X1P[L]
            
            print(f"Замена точки {SP}: улучшение = {MAXDEL:.6e}")
            iteration_count += 1
            
            # Вывод текущего плана после замены
            print("Текущий план после замены:")
            for I in range(N):
                print(f"  Точка {I+1}: X1={Z[I, 0]:7.4f}, X2={Z[I, 1]:7.4f}")
        else:
            if SP > 0:
                print(f"\nОПТИМАЛЬНЫЙ ПЛАН НАЙДЕН!")
                print(f"Точность: {E}, достигнутое улучшение: {MAXDEL:.6e}")
            else:
                print(f"\nДальнейшее улучшение невозможно.")
            break
    
    # Вывод финального плана
    print(f"\nФИНАЛЬНЫЙ ОПТИМАЛЬНЫЙ ПЛАН:")
    print("Точка  X1      X2")
    for I in range(N):
        print(f"{I+1:5d}  {Z[I, 0]:7.4f}  {Z[I, 1]:7.4f}")
    
    final_det_info = DET(Z)
    final_det_disp = 1.0 / final_det_info if final_det_info != 0 else float('inf')
    
    print(f"\nФинальное значение определителя информационной матрицы: {final_det_info:.6e}")
    print(f"Финальное значение определителя дисперсионной матрицы: {final_det_disp:.6e}")
    
    efficiency = (final_det_info ** (1/M)) / N if final_det_info > 0 else 0
    print(f"Эффективность плана: {efficiency:.6f}")

def generate_initial_plan(N, Q):
    """Генерация начального плана эксперимента"""
    Z = np.zeros((150, 10))
    
    # Начальный план
    base_points = [
        [0.2, 0.4],
        [-0.5, 0.3], 
        [-0.1, -0.2],
        [-0.1, 0.8]
    ]
    
    # Заполняем план базовыми точками
    for i in range(min(N, len(base_points))):
        for L in range(Q):
            Z[i, L] = base_points[i][L]
    
    # Если нужно больше точек, добавляем случайные
    if N > len(base_points):
        for i in range(len(base_points), N):
            for L in range(Q):
                Z[i, L] = random.choice([-1.0, 0.0, 1.0])
    
    return Z

def DET(Z1):
    """Вычисление определителя информационной матрицы"""
    global M, N, Q, D
    X = np.zeros(10)
    Y = np.zeros(100)
    
    D = np.zeros((100, 100))
    
    for I in range(N):
        for L in range(Q):
            X[L] = Z1[I, L]
        
        MODEL(X, Y)
        
        for J in range(M):
            for K in range(M):
                D[J, K] += EF(X) * Y[J] * Y[K]
    
    D_sub = D[:M, :M]
    
    if np.linalg.matrix_rank(D_sub) < M:
        return 0.0
    
    DETERM = np.linalg.det(D_sub)
    return DETERM

def FED():
    """Вычисление меры улучшения плана при замене точки"""
    global M, N, Q, X0, X1, D, DELTA
    Y0 = np.zeros(100)
    Y1 = np.zeros(100)
    
    MODEL(X0, Y0)
    MODEL(X1, Y1)
    
    D_sub = D[:M, :M]
    
    if np.linalg.matrix_rank(D_sub) < M:
        DELTA = -1e10
        return
    
    try:
        D_inv = np.linalg.inv(D_sub)
    except np.linalg.LinAlgError:
        DELTA = -1e10
        return
    
    DY0 = 0.0
    for J in range(M):
        for K in range(M):
            DY0 += Y0[J] * D_inv[J, K] * Y0[K]
    
    DY1 = 0.0
    for J in range(M):
        for K in range(M):
            DY1 += Y1[J] * D_inv[J, K] * Y1[K]
    
    DY01 = 0.0
    for J in range(M):
        for K in range(M):
            DY01 += Y0[J] * D_inv[J, K] * Y1[K]
    
    DELTA = DY1 - DY0 - DY0 * DY1 + DY01 * DY01

def EF(X):
    """Функция веса точки"""
    return 1.0

def MODEL(X, Y):
    """Математическая модель"""
    Y[0] = 1.0
    Y[1] = X[0]
    Y[2] = X[1]

if __name__ == "__main__":
    main()