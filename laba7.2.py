# -*- coding: cp1251 -*-
import turtle
from math import sqrt
from random import uniform

# Настройка экрана
screen = turtle.Screen()
screen.title("Лабораторная работа №7. Задание 2 (Вариант 20)")
screen.setup(width=0.8, height=0.8)
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

# Границы области генерации точек
x_min, x_max = -1.0, 6.0
y_min, y_max = -4.0, 6.0
S_rect = (x_max - x_min) * (y_max - y_min)  # Площадь прямоугольника = 70

# Автоматическое масштабирование под размер окна
win_w = screen.window_width()
win_h = screen.window_height()
scale_x = (win_w * 0.75) / (x_max - x_min)
scale_y = (win_h * 0.75) / (y_max - y_min)
scale = min(scale_x, scale_y)

offset_x = -((x_min + x_max) / 2) * scale
offset_y = -((y_min + y_max) / 2) * scale

def to_screen(x, y):
    return offset_x + x * scale, offset_y + y * scale

# 1. Отрисовка осей координат и градаций
t.color("black")
t.pensize(2)

# Ось X
t.penup()
t.goto(to_screen(x_min - 0.5, 0))
t.pendown()
t.goto(to_screen(x_max + 0.5, 0))
t.write("  X", font=("Arial", 12, "bold"))

# Ось Y
t.penup()
t.goto(to_screen(0, y_min - 0.5))
t.pendown()
t.goto(to_screen(0, y_max + 0.5))
t.write("  Y", font=("Arial", 12, "bold"))

# Деления на осях
t.pensize(1)
for i in range(int(x_min), int(x_max) + 1):
    sx, sy = to_screen(i, 0)
    t.penup()
    t.goto(sx, sy - 5)
    t.pendown()
    t.goto(sx, sy + 5)
    if i != 0:
        t.penup()
        t.goto(sx - 5, sy - 20)
        t.write(str(i), font=("Arial", 9, "normal"))

for j in range(int(y_min), int(y_max) + 1):
    sx, sy = to_screen(0, j)
    t.penup()
    t.goto(sx - 5, sy)
    t.pendown()
    t.goto(sx + 5, sy)
    if j != 0:
        t.penup()
        t.goto(sx - 22, sy - 6)
        t.write(str(j), font=("Arial", 9, "normal"))

# 2. Метод Монте-Карло (10 000 испытаний)
N = 10000
hits = 0

for _ in range(N):
    x = uniform(x_min, x_max)
    y = uniform(y_min, y_max)
    sx, sy = to_screen(x, y)
    t.penup()
    t.goto(sx, sy)

    # Условие для обеих заштрихованных областей на рисунке 20:
    # 1) Верхняя часть: y >= 0, x >= y (под лучом y=x) и y >= (x-2)^2 - 3
    # 2) Нижний лепесток: y <= 0, y <= -x (под лучом y=-x) и y >= (x-2)^2 - 3
    in_top = (y >= 0) and (x >= y) and (y >= (x - 2)**2 - 3)
    in_bottom = (y <= 0) and (y <= -x) and (y >= (x - 2)**2 - 3)

    if in_top or in_bottom:
        hits += 1
        t.dot(3, "green")      # Попадание в заштрихованную область
    else:
        t.dot(2, "lightgray")  # Промах

# 3. Отрисовка контуров графиков для чёткости границ
t.color("black")
t.pensize(2)

# График x = |y| (лучи y = x и y = -x при x >= 0)
t.penup()
t.goto(to_screen(5.5, 5.5))
t.pendown()
t.goto(to_screen(0, 0))
t.goto(to_screen(3.5, -3.5))

# График параболы y = (x - 2)^2 - 3
t.penup()
first = True
x_cur = -0.8
while x_cur <= 5.0:
    y_cur = (x_cur - 2)**2 - 3
    if y_min <= y_cur <= y_max:
        if first:
            t.goto(to_screen(x_cur, y_cur))
            t.pendown()
            first = False
        else:
            t.goto(to_screen(x_cur, y_cur))
    x_cur += 0.05

# 4. Расчёт точной площади (сумма площадей двух областей) и погрешности
S_mc = S_rect * (hits / N)

# Точки пересечения параболы с y = -x: x^2 - 3x + 1 = 0
x1_low = (3 - sqrt(5)) / 2   # ~ 0.3820
x2_low = (3 + sqrt(5)) / 2   # ~ 2.6180

# Точки пересечения параболы с осью X (y = 0): (x - 2)^2 - 3 = 0
x1_zero = 2 - sqrt(3)        # ~ 0.2679
x2_zero = 2 + sqrt(3)        # ~ 3.7321

# Точка пересечения параболы с y = x: x^2 - 5x + 1 = 0
x2_high = (5 + sqrt(21)) / 2 # ~ 4.7913

# Площадь нижнего лепестка: интеграл от x1_low до x2_low от (-x - ((x-2)^2 - 3)) dx
F_bot = lambda x: -x**3 / 3 + 1.5 * x**2 - x
S_bottom = F_bot(x2_low) - F_bot(x1_low)

# Площадь верхней части: треугольник под y=x от 0 до x2_high минус парабола от x1_zero до x2_zero
F_par = lambda x: x**3 / 3 - 2 * x**2 + x
S_par_below_x = -(F_par(x2_zero) - F_par(x1_zero))  # площадь сегмента параболы ниже оси X
S_top = (0.5 * x2_high**2) - S_par_below_x
S_real = S_top + S_bottom
error_percent = abs(S_mc - S_real) / S_real * 100

# Вывод заголовка с результатами
t.penup()
t.goto(0, win_h * 0.43)
t.color("darkblue")
header = (
    f"Метод Монте-Карло (N = {N}): S_прибл = {S_mc:.4f} | "
    f"S_точн = {S_real:.4f} | Погрешность = {error_percent:.2f}%"
)
t.write(header, align="center", font=("Arial", 12, "bold"))

print(f"Всего испытаний: {N}")
print(f"Попаданий в область: {hits}")
print(f"Площадь (Монте-Карло): {S_mc:.4f}")
print(f"Площадь (интеграл):    {S_real:.4f}")
print(f"Относительная ошибка:  {error_percent:.2f}%")

screen.update()
screen.mainloop()
    main()
