import math


def calculate_factorial(n):
    """Обчислення факторіалу за допомогою циклу while"""
    if n < 0:
        return "Помилка: число має бути невід'ємним!"
    result = 1
    current = 1
    while current <= n:
        result *= current
        current += 1
    return result

def geometry_calculator(figure_type, *args):
    """Розрахунок фігур за допомогою умовних конструкцій"""
    figure = figure_type.lower()
    
    if figure == "коло":
        radius = args[0]
        area = math.pi * (radius ** 2)
        perimeter = 2 * math.pi * radius
        return f"Коло: Площа = {area:.2f}, Периметр (довжина) = {perimeter:.2f}"
        
    elif figure == "прямокутник":
        a, b = args[0], args[1]
        area = a * b
        perimeter = 2 * (a + b)
        return f"Прямокутник: Площа = {area:.2f}, Периметр = {perimeter:.2f}"
        
    else:
        return "Невідомий тип фігури!"


class EvenNumbersIterator:
    """Кастомний ітератор для перебору парних чисел до заданого ліміту"""
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration
        val = self.current
        self.current += 2
        return val

def squares_generator(n):
    """Функція-генератор, що повертає квадрати чисел від 1 до N"""
    for i in range(1, n + 1):
        yield i ** 2

def main():
    print("--- 1. Базові оператори, умови та цикли ---")
    num = 5
    print(f"Факторіал числа {num}: {calculate_factorial(num)}")
    print(geometry_calculator("Прямокутник", 5, 10))
    print(geometry_calculator("Коло", 4))
    print("-" * 40)

    print("\n--- 2. Робота зі структурами даних ---")
    fruits = ["яблуко", "банан", "апельсин"]
    fruits.append("ківі")
    print(f"Список (модифікований): {fruits}")

    coordinates = (50.45, 30.52) # Координати Києва
    print(f"Кортеж (незмінний): {coordinates}")

    student = {"ім'я": "Олексій", "курс": 3, "спеціальність": "Комп'ютерна інженерія"}
    print(f"Словник: Студент {student['ім\'я']}, курс {student['курс']}")
    print("-" * 40)

    print("\n--- 3. Ітератори та Генератори ---")
    print("Кастомний ітератор парних чисел (до 6):", end=" ")
    even_iter = EvenNumbersIterator(6)
    for number in even_iter:
        print(number, end=" ")
    print()

    print("Генератор квадратів чисел (до 5):", end=" ")
    for square in squares_generator(5):
        print(square, end=" ")
    print("\n" + "-" * 40)

if __name__ == "__main__":
    main()
