#!/usr/bin/env python
# coding: utf-8

# In[1]:


from numpy import zeros, linspace, pi, sqrt, linalg
from matplotlib.pyplot import style, figure, axes
from celluloid import Camera
from IPython import get_ipython
get_ipython().run_line_magic('matplotlib', 'qt')

# Функция f подготавливает массив, содержащий элементы вектор-функции  (правая часть системы ОДУ)
def f(u,g,mass_1,mass_2,l_1,l_2) :
    f = zeros(10)
    f[0] = u[4]
    f[1] = u[5]
    f[2] = u[6]
    f[3] = u[7]
    f[4] = u[8]/mass_1*2*u[0] - u[9]/mass_1*2*(u[2] - u[0])
    f[5] = -g + u[8]/mass_1*2*u[1] - u[9]/mass_1*2*(u[3] - u[1])
    f[6] = u[9]/mass_2*2*(u[2] - u[0])
    f[7] = -g + u[9]/mass_2*2*(u[3] - u[1])
    f[8] = u[0]**2 + u[1]**2 - l_1**2
    f[9] = (u[2] - u[0])**2 + (u[3] - u[1])**2 - l_2**2
    return f

# Функция подготавливает массив для матрицы D
def D() :
    D = zeros((10,10))
    # Задаются ненулевые диагональные элементы матрицы D
    for i in range(8) :
        D[i,i] = 1.
    return D

# Функция подготавливает массив для матрицы Якоби f_u
def f_u(u,mass_1,mass_2,) :
    f_u = zeros((10,10))
    f_u[0,4] = 1.
    f_u[1,5] = 1.
    f_u[2,6] = 1.
    f_u[3,7] = 1.
    f_u[4,0] = u[8]/mass_1*2 + u[9]/mass_1*2
    f_u[4,2] = -u[9]/mass_1*2
    f_u[4,8] = 1/mass_1*2*u[0]
    f_u[4,9] = -1/mass_1*2*(u[2] - u[0])
    f_u[5,1] = u[8]/mass_1*2 + u[9]/mass_1*2
    f_u[5,3] = -u[9]/mass_1*2
    f_u[5,8] = 1/mass_1*2*u[1]
    f_u[5,9] = -1/mass_1*2*(u[3] - u[1])
    f_u[6,0] = -u[9]/mass_2*2
    f_u[6,2] = u[9]/mass_2*2
    f_u[6,9] = 1/mass_2*2*(u[2] - u[0])
    f_u[7,1] = -u[9]/mass_2*2
    f_u[7,3] = u[9]/mass_2*2
    f_u[7,9] = 1/mass_2*2*(u[3] - u[1])
    f_u[8,0] = 2*u[0]
    f_u[8,1] = 2*u[1]
    f_u[9,0] = -2*(u[2] - u[0])
    f_u[9,1] = -2*(u[3] - u[1])
    f_u[9,2] = 2*(u[2] - u[0])
    f_u[9,3] = 2*(u[3] - u[1])
    return f_u

#начальные условия
t_0 = 0.;
T = 14.16
print("Введите начальную х-координату первого шарика")
x_1_0 = float(input());
print("Введите начальную у-координату первого шарика")
y_1_0 = float(input());
print("Введите начальную х-координату второго шарика")
x_2_0 = float(input());
print("Введите начальную у-координату второго шарика")
y_2_0 = float(input()) ;
print("Введите проекцию начальной скорости на х первого шарика")
v_1_x_0 = float(input());
print("Введите проекцию начальной скорости на у первого шарика")
v_1_y_0 = float(input());
print("Введите проекцию начальной скорости на х второго шарика")
v_2_x_0 = float(input());
print("Введите проекцию начальной скорости на у второго шарика")
v_2_y_0 = float(input()) ;
g = 9.81;
print("Введите длину первой нити")
l_1 = float(input());
print("Введите длину второй нити")
l_2 = float(input());
print("Введите массу первого шарика")
mass_1 = float(input());
print("Введите массу второго шарика")
mass_2 = float(input())
# Множитель Лагранжа
lambda_1_0 = lambda_2_0 = 100.
# параметр схемы
alpha = (1 + 1j)/2 # схема Розенброка с комплексным коэффициентом

# Определение числа интервалов сетки, на которой будет искаться приближённое решение
M = 5000
# Определение сетки
tau = (T - t_0)/M
t = linspace(t_0,T,M + 1)

# Выделение памяти под массив сеточных значений решения системы ОДУ
# В строке с номером m этого массива хранятся сеточные значения решения,
# соответствующие моменту времени t_m
u = zeros((M + 1,10))

# Задание начальных условий
u[0,:] = [x_1_0, y_1_0, x_2_0, y_2_0, v_1_x_0, v_1_y_0, v_2_x_0, v_2_y_0,
lambda_1_0, lambda_2_0]

# Реализация схемы из семейства ROS1
for m in range(M) :
    w_1 = linalg.solve(D() - alpha*tau*f_u(u[m],mass_1,mass_2),        f(u[m],g,mass_1,mass_2,l_1,l_2))
    u[m + 1] = u[m] + tau*w_1.real

# Анимация отрисовки решения
style.use('dark_background')
fig = figure()
camera = Camera(fig)
print("Выберем масштаб по осям")
print ("Минимальный х=")
x1 = float(input())
print ("Максимальный х=")
x2 = float(input())
print ("Минимальный y=")
y1 = float(input())
print ("Максимальный y=")
y2 = float(input())
ax = axes(xlim=(x1,x2), ylim=(y1,y2))
ax.set_aspect('equal'); ax.set_xlabel('x'); ax.set_ylabel('y')
for m in range(M + 1) :
    ax.plot(0,0, color="green", marker='o', markersize=5)
    ax.plot((-2,2),(0,0),'-', color="white")
    #рисуем подвес 1
    ax.plot((0,u[m,0]),(0,u[m,1]), color="blue")
    #рисуем груз 1
    ax.plot(u[m,0],u[m,1], color="white", marker='o', markersize=12)
    #рисуем подвес 2
    ax.plot((u[m,0],u[m,2]),(u[m,1],u[m,3]), color="green")
    #рисуем груз 2
    ax.plot(u[m,2],u[m,3], color="white", marker='o', markersize=6)
    #рисуем след груза 1
    ax.plot(u[:m,0],u[:m,1],'-g',linewidth=1)
    #рисуем след груза 2
    ax.plot(u[:m,2],u[:m,3],'-w',linewidth=1)
    if m%5==0 : # Сохраняем только каждый пятый кадр
        camera.snap()
animation = camera.animate(interval=15, repeat=False, blit=True)


# In[ ]:





# In[ ]:





# In[ ]:




