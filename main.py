# +----------------------------------------------------------------------------+
# | CARDUITECH v1.0.0
# +----------------------------------------------------------------------------+
# | Copyright (c) 2026 - 2026, CARDUITECH.COM (www.carduitech.com)
# | Vanessa Reteguín <vanessa@reteguin.com>
# | Released under the MIT license
# | www.carduitech.com/license/
# +----------------------------------------------------------------------------+
# | Author.......: Vanessa Reteguín <vanessa@reteguin.com>
# | First release: February 7th, 2026
# | Last update..: February 21th, 2026
# | WhatIs.......: Algorithmic Complexity Visualizer - Main
# +----------------------------------------------------------------------------++
# ------------------------- Instructions -----------------------
# DONE: Función Factorial iterativa
# DONE: Función Factorial recursiva
# DONE: Función Fibonacci iterativa
# DONE: Función Fibonacci recursiva
# DONE: Función Búsqueda binaria iterativa
# DONE: Función Búsqueda binaria recursiva


# DONE: Gráfico complejidad Factorial iterativo vs recursivo
# DONE: Gráfico complejidad Fibonacci iterativo vs recursivo
# DONE: Gráfico complejidad Búsqueda binaria iterativo vs recursivo

# ------------ Resources / Documentation involved -------------
# Complejidad Algorítmica sin llorar - Notación Big O: https://youtu.be/UPDjjuz1Hkw?si=fBQm748tNu2ADtHK
# ¿Cómo obtener la notación asintótica a partir de código?: https://youtu.be/-UVgjxp5Tyg?si=qOK4SMQiLQMFh2ba

# ------------------------- Libraries -------------------------
import matplotlib.pyplot as plt
import time
import random

# ------------------------- Functions -------------------------
def factorial_recursive(num: int) -> int:
    if num <= 1:
        return num
    else:
        return num * factorial_recursive(num - 1)

def factorial_iterative(num: int) -> int:
    temp = 1
    for i in range(1, num + 1):
        temp *= i

    return temp

def fibonacci_recursive(num: int) -> int:
    if num == 0:
        return 0
    elif num == 1:
        return 1
    else:
        return fibonacci_recursive(num - 1) + fibonacci_recursive(num - 2)

def fibonacci_iterative(num: int) -> int:
    if num == 0:
        return 0
    elif num == 1:
        return 1
    else:
        temp = 0
        a = 0
        b = 0
        for i in range(0, num):
            if i == 1:
                a = 1
            temp = a + b
            b = a
            a = temp

        return temp
    
def binary_search_iterative(heap, needle):
    low = 0
    high = len(heap) - 1
    while low <= high:
        mid = low + (high - low) // 2

        if heap[mid] == needle:
            return mid
        elif heap[mid] < needle:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search(heap, needle, left, right):
    if left > right:
        return -1

    mid = int(left + (right-left) / 2)

    if needle == heap[mid]:
        return mid
    elif needle < heap[mid]:
        return binary_search(heap, needle, left, mid - 1)
    else:
        return binary_search(heap, needle, mid + 1, right)

def binary_search_recursive(heap, needle):
    return binary_search(heap, needle, 0, len(heap) - 1)

# Gráfica de complejidad algorítmica
def plot_algorithmic_complexity(algorithms):
    plt.title(f'Complejidad temporal')
    plt.xlabel('Elemento en el que se evalúa la función')
    plt.ylabel('Tiempo (segundos)')
    plt.plot(figsize=(10, 8))

    all_timelines = {}
    step = 15

    for i in algorithms:
        all_timelines[f"{i.__name__}"] = []

        for j in range(step):
            start_time = time.time()
            i(j)  # Function do your thing
            end_time = time.time()
            duration = end_time - start_time

            all_timelines[f"{i.__name__}"].append(duration)

        plt.plot(all_timelines[f"{i.__name__}"], label=f"{i.__name__}")

    plt.legend()
    plt.show()

def plot_algorithmic_complexity_for_list(algorithms):
    plt.title(f'Complejidad temporal')
    plt.xlabel('Cantidad de elementos en los que se evalúa la función')
    plt.ylabel('Tiempo (segundos)')
    plt.plot(figsize=(10, 8))

    all_timelines = {}
    step = 100

    for i in algorithms:
        all_timelines[f"{i.__name__}"] = []

        for j in range(1,step):
            heap = list(range(j))
            random.shuffle(heap)
            needle = random.choice(heap)

            start_time = time.time()

            i(heap, needle)  # Function do your thing
            end_time = time.time()
            duration = end_time - start_time

            all_timelines[f"{i.__name__}"].append(duration)

        plt.plot(all_timelines[f"{i.__name__}"], label=f"{i.__name__}")

    plt.legend()
    plt.show()

# ------------------------- Variables -------------------------
# functions = [factorial_iterative, factorial_recursive]
functions = [fibonacci_iterative, fibonacci_recursive]
# functions = [binary_search_iterative, binary_search_recursive]

# --------------------------- Code ----------------------------
plot_algorithmic_complexity(functions)
# plot_algorithmic_complexity_for_list(functions)

