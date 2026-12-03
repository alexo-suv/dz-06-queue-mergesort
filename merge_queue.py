# -*- coding: utf-8 -*-
"""
Домашнее задание: очереди и сортировка слиянием.

Задание 1: класс Queue (enqueue, dequeue, is_empty, peek).
Задание 2: симуляция обработки задач в очереди.
Задание 3: сортировка слиянием (MergeSort) с примером использования.
Задание 4: замеры времени MergeSort против сортировки пузырьком + график.
"""

import random
import time
import matplotlib.pyplot as plt


# ---------- Задание 1. Класс Queue ----------

class Queue:
    """
    Очередь (FIFO — первым пришёл, первым ушёл).

    Реализована на списке: enqueue добавляет в конец,
    dequeue снимает с начала.

    Сложность:
        enqueue, is_empty — O(1);
        dequeue, peek — O(n): удаление из начала списка сдвигает
        остальные элементы.
    """

    def __init__(self):
        self._items = []

    def enqueue(self, item):
        """Добавить элемент в конец очереди."""
        self._items.append(item)

    def dequeue(self):
        """Удалить и вернуть первый элемент очереди."""
        if not self._items:
            raise IndexError("dequeue из пустой очереди")
        return self._items.pop(0)

    def is_empty(self):
        """Проверить, пуста ли очередь."""
        return len(self._items) == 0

    def peek(self):
        """Посмотреть первый элемент без удаления."""
        if not self._items:
            raise IndexError("peek из пустой очереди")
        return self._items[0]

    def __len__(self):
        return len(self._items)


# ---------- Задание 2. Симуляция обработки задач ----------

def process_tasks(tasks, start_time=0):
    """
    Симуляция обработки задач в очереди.

    tasks — список пар (название_задачи, время_выполнения).
    Возвращает список строк: задача и время её завершения.
    Время условное (в единицах), не настенные часы — так удобно
    видеть порядок обработки и суммарную загрузку.

    Сложность: O(n) по числу задач.
    """
    queue = Queue()
    for task in tasks:
        queue.enqueue(task)

    results = []
    current_time = start_time
    while not queue.is_empty():
        name, duration = queue.dequeue()
        current_time += duration
        results.append(f"{name}: завершится в момент времени {current_time}")
    return results


# ---------- Задание 3. Сортировка слиянием ----------

def merge_sort(lst):
    """
    Сортировка слиянием (MergeSort).

    Делим список пополам, рекурсивно сортируем половины,
    затем сливаем два отсортированных списка в один.

    Сложность:
        Время — O(n log n) в любом случае: деление пополам даёт
        log n уровней рекурсии, слияние на каждом уровне — O(n).
        Память — O(n): слияние создаёт новые списки.
    """
    if len(lst) <= 1:                      # база рекурсии
        return list(lst)
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])           # делим
    right = merge_sort(lst[mid:])
    return merge(left, right)              # сливаем


def merge(left, right):
    """Слияние двух отсортированных списков в один — O(len(left) + len(right))."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:            # <= сохраняет стабильность сортировки
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])                # остатки одного из списков
    result.extend(right[j:])
    return result


# ---------- Задание 4. Сортировка пузырьком для сравнения ----------

def bubble_sort(lst):
    """
    Сортировка пузырьком — для сравнения в задании 4.

    Сложность: O(n^2) по времени, O(1) по памяти.
    """
    result = list(lst)
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:  # обменов не было — список уже отсортирован
            break
    return result


# ---------- Проверки, симуляция, замеры ----------

if __name__ == "__main__":
    # Задание 1: проверка очереди
    print("Задание 1. Класс Queue:")
    q = Queue()
    print("  is_empty после создания:", q.is_empty())
    for x in ("A", "B", "C"):
        q.enqueue(x)
    print("  размер после 3 enqueue:", len(q))
    print("  peek:", q.peek())
    order = [q.dequeue() for _ in range(3)]
    print("  порядок dequeue (FIFO):", order)
    print("  is_empty после dequeue:", q.is_empty())
    try:
        q.dequeue()
    except IndexError as e:
        print("  dequeue из пустой очереди ->", e)

    # Задание 2: симуляция обработки задач
    print("\nЗадание 2. Обработка задач в очереди:")
    tasks = [("Задача 1", 3), ("Задача 2", 5), ("Задача 3", 2), ("Задача 4", 4)]
    for line in process_tasks(tasks):
        print(" ", line)

    # Задание 3: пример использования MergeSort
    print("\nЗадание 3. MergeSort:")
    example = [38, 27, 43, 3, 9, 82, 10]
    print(f"  {example} -> {merge_sort(example)}")

    # Проверка корректности
    test_lists = [
        [], [1], [3, 1, 2], [5, 5, 5, 5],
        [9, 8, 7, 6, 5, 4, 3, 2, 1],
        [random.randint(0, 100) for _ in range(50)],
    ]
    for lst in test_lists:
        assert merge_sort(lst) == sorted(lst)
        assert bubble_sort(lst) == sorted(lst)
    print("\nПроверка корректности: MergeSort и пузырёк работают верно")

    # Задание 4: замеры MergeSort против пузырька
    sizes = [10, 100, 500, 1000, 2000, 5000]
    runs = 3
    ms_times, bs_times = [], []

    random.seed(42)
    for n in sizes:
        ms_total, bs_total = 0.0, 0.0
        for _ in range(runs):
            data = [random.randint(0, 10**6) for _ in range(n)]
            start = time.perf_counter()
            merge_sort(data)
            ms_total += time.perf_counter() - start
            start = time.perf_counter()
            bubble_sort(data)
            bs_total += time.perf_counter() - start
        ms_times.append(ms_total / runs)
        bs_times.append(bs_total / runs)

    print(f"\nЗамеры (среднее время, {runs} прогона на размер):")
    print(f"{'Размер':>8} | {'MergeSort, с':>13} | {'Пузырёк, с':>11} | {'Ускорение':>10}")
    for n, tm, tb in zip(sizes, ms_times, bs_times):
        print(f"{n:>8} | {tm:>13.6f} | {tb:>11.5f} | {tb / tm:>9.1f}x")

    # График
    plt.figure(figsize=(8, 5))
    plt.plot(sizes, ms_times, 'o-', label='MergeSort O(n log n)')
    plt.plot(sizes, bs_times, 's-', label='Пузырёк O(n^2)')
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Размер списка n')
    plt.ylabel('Время сортировки (секунды), лог. шкала')
    plt.title('Сравнение MergeSort и сортировки пузырьком')
    plt.legend()
    plt.grid(True, which='both', alpha=0.3)
    plt.tight_layout()
    plt.savefig('merge_comparison.png', dpi=150)
    print("\nГрафик сохранён в файл merge_comparison.png")
