# README

[Русский](#русский) | [English](#english)

---

## Русский

# Точный D-оптимальный план эксперимента на кубе

Программа на Python для вычисления **синтеза точных D-оптимальных планов** методом итеративного улучшения.  
Используется модель вида:

\[
y = θ₀ + θ₁·x₁ + θ₂·x₂
\]

---

# Запуск

Требуется Python **3.8+** и библиотека **NumPy**.

Установка зависимостей:
```bash
pip install numpy 
``` 
--- 

# В коде можно настроить:

* Q — количество факторов

* M — число параметров модели

* NJ  — уровень факторов

* N0, N1 — уровни для первого и второго факторов соответсвенно

* E — точность оптимизации 

--- 

# Входные данные 

Программа запрашивает **N** - число точек плана. 

---

# Пример вывода 
```text
============================================================
ПРОГРАММА ПОИСКА ОПТИМАЛЬНОГО ПЛАНА ЭКСПЕРИМЕНТА
Метод Федорова для D-оптимальности
============================================================
Введите N (число точек плана): 4

Генерация начального плана из 4 точек...

ПАРАМЕТРЫ ЗАДАЧИ:
  Точность поиска: 0.001
  Число факторов: 2
  Число параметров модели: 3
  Число точек плана: 4
  Уровни 1-го фактора: -1.0000 -0.9000 -0.8000 -0.7000 -0.6000 -0.5000 -0.4000 -0.3000 -0.2000 -0.1000  0.0000  0.1000  0.2000  0.3000  0.4000  0.5000  0.6000  0.7000  0.8000  0.9000  1.0000
  Уровни 2-го фактора: -1.0000 -0.9000 -0.8000 -0.7000 -0.6000 -0.5000 -0.4000 -0.3000 -0.2000 -0.1000  0.0000  0.1000  0.2000  0.3000  0.4000  0.5000  0.6000  0.7000  0.8000  0.9000  1.0000
  Всего возможных комбинаций: 441

НАЧАЛО РАСЧЕТА...
Начальный определитель информационной матрицы: 4.982000e-01
Начальный определитель дисперсионной матрицы: 2.007226e+00

--- ИТЕРАЦИЯ 0 ---
Определитель информационной матрицы: 4.982000e-01
Определитель дисперсионной матрицы: 2.007226e+00
Найдено возможных улучшений: 6
Замена точки 1: улучшение = 5.093537e+00
Текущий план после замены:
  Точка 1: X1= 1.0000, X2=-1.0000
  Точка 2: X1=-0.5000, X2= 0.3000
  Точка 3: X1=-0.1000, X2=-0.2000
  Точка 4: X1=-0.1000, X2= 0.8000

--- ИТЕРАЦИЯ 1 ---
Определитель информационной матрицы: 3.035800e+00
Определитель дисперсионной матрицы: 3.294025e-01
Найдено возможных улучшений: 2
Замена точки 3: улучшение = 6.051123e+00
Текущий план после замены:
  Точка 1: X1= 1.0000, X2=-1.0000
  Точка 2: X1=-0.5000, X2= 0.3000
  Точка 3: X1=-1.0000, X2=-1.0000
  Точка 4: X1=-0.1000, X2= 0.8000

--- ИТЕРАЦИЯ 2 ---
Определитель информационной матрицы: 2.140580e+01
Определитель дисперсионной матрицы: 4.671631e-02
Найдено возможных улучшений: 12
Замена точки 2: улучшение = 7.303721e-01
Текущий план после замены:
  Точка 1: X1= 1.0000, X2=-1.0000
  Точка 2: X1= 1.0000, X2= 1.0000
  Точка 3: X1=-1.0000, X2=-1.0000
  Точка 4: X1=-0.1000, X2= 0.8000

--- ИТЕРАЦИЯ 3 ---
Определитель информационной матрицы: 3.704000e+01
Определитель дисперсионной матрицы: 2.699784e-02
Найдено возможных улучшений: 13
Замена точки 4: улучшение = 7.278618e-01
Текущий план после замены:
  Точка 1: X1= 1.0000, X2=-1.0000
  Точка 2: X1= 1.0000, X2= 1.0000
  Точка 3: X1=-1.0000, X2=-1.0000
  Точка 4: X1=-1.0000, X2= 1.0000

--- ИТЕРАЦИЯ 4 ---
Определитель информационной матрицы: 6.400000e+01
Определитель дисперсионной матрицы: 1.562500e-02
Найдено возможных улучшений: 0

Дальнейшее улучшение невозможно.

ФИНАЛЬНЫЙ ОПТИМАЛЬНЫЙ ПЛАН:
Точка  X1      X2
    1   1.0000  -1.0000
    2   1.0000   1.0000
    3  -1.0000  -1.0000
    4  -1.0000   1.0000

Финальное значение определителя информационной матрицы: 6.400000e+01
Финальное значение определителя дисперсионной матрицы: 1.562500e-02
Эффективность плана: 1.000000 
```

--- 

## English 

# Exact D-optimal experimental design on the cube 

A Python program for **computing exact D-optimal experimental designs** using an iterative improvement method.
The following model is used: 

\[
y = θ₀ + θ₁·x₁ + θ₂·x₂
\]  

--- 

# Run 

Requires Python **3.8+** and the **NumPy** library. 

Install dependencies:
```bash
pip install numpy 
``` 
--- 

# In the code, you can configure:

* Q — number of factors

* M - the number of model parameters

* NJ — the level of factors

* N0, N1 — levels for the first and second factors, respectively

* E — optimization accuracy 

--- 

# Input data 

The program requests **N** - the number of plan points. 

---

# Output example 
```text
============================================================
THE PROGRAM FOR FINDING THE OPTIMAL EXPERIMENTAL PLAN
Fedorov's method for D-optimality
============================================================
Enter N (the number of plan points): 4

Generating an initial plan of 4 points...

TASK PARAMETERS:
  Search accuracy: 0.001
  Number of factors: 2
Number of model parameters: 3
  Number of plan points: 4
  Levels of the 1st factor: -1.0000 -0.9000 -0.8000 -0.7000 -0.6000 -0.5000 -0.4000 -0.3000 -0.2000 -0.1000 0.0000 0.1000 0.2000 0.3000 0.4000 0.5000 0.6000 0.7000 0.8000 0.9000 1.0000
  Levels of the 2nd factor: -1.0000 -0.9000 -0.8000 -0.7000 -0.6000 -0.5000 -0.4000 -0.3000 -0.2000 -0.1000 0.0000 0.1000 0.2000 0.3000 0.4000 0.5000 0.6000 0.7000 0.8000 0.9000 1.0000
  Total possible combinations: 441

THE BEGINNING OF THE CALCULATION...
The initial determinant of the information matrix: 4.982000e-01
The initial determinant of the variance matrix is 2.007226e+00

--- ITERATION 0 ---
The determinant of the information matrix: 4.982000e-01
Determinant of the variance matrix: 2.007226e+00
Possible improvements found: 6
Replacing point 1: improvement = 5.093537e+00
Current plan after replacement:
  Point 1: X1= 1.0000, X2=-1.0000
  Point 2: X1=-0.5000, X2= 0.3000
  Point 3: X1=-0.1000, X2=-0.2000
  Point 4: X1=-0.1000, X2= 0.8000

--- ITERATION 1 ---
Determinant of the information matrix: 3.035800e+00
Determinant of the variance matrix: 3.294025e-01
Possible improvements found: 2
Replacing point 3: improvement = 6.051123e+00
Current plan after replacement:
  Point 1: X1= 1.0000, X2=-1.0000
  Point 2: X1=-0.5000, X2= 0.3000
  Point 3: X1=-1.0000, X2=-1.0000
  Point 4: X1=-0.1000, X2= 0.8000

--- ITERATION 2 ---
Determinant of the information matrix: 2.140580e+01
Determinant of the dispersion matrix: 4.671631e-02
Possible improvements found: 12
Replacing point 2: improvement = 7.303721e-01
Current plan after replacement:
  Point 1: X1= 1.0000, X2=-1.0000
  Point 2: X1= 1.0000, X2= 1.0000
  Point 3: X1=-1.0000, X2=-1.0000
  Point 4: X1=-0.1000, X2= 0.8000

--- ITERATION 3 ---
Determinant of the information matrix: 3.704000e+01
Determinant of the variance matrix: 2.699784e-02
Possible improvements found: 13
Replacing point 4: improvement = 7.278618e-01
Current plan after replacement:
  Point 1: X1= 1.0000, X2=-1.0000
  Point 2: X1= 1.0000, X2= 1.0000
  Point 3: X1=-1.0000, X2=-1.0000
  Point 4: X1=-1.0000, X2= 1.0000

--- ITERATION 4 ---
Determinant of the information matrix: 6.400000e+01
Determinant of the dispersion matrix: 1.562500e-02
Possible improvements found: 0

No further improvement is possible.

THE FINAL OPTIMAL PLAN:
Point X1 X2
    1   1.0000  -1.0000
    2   1.0000   1.0000
    3  -1.0000  -1.0000
    4  -1.0000   1.0000

The final value of the determinant of the information matrix: 6.400000e+01
The final value of the determinant of the variance matrix is 1.562500e-02
Plan efficiency: 1.000000
``