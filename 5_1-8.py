import pandas as pd
import numpy as np
import os

series_langs = None
df_grades = None
prices = None
df_edu = None
products = None
fishing_log = None


def task1():
    global series_langs
    K = int(input("Введіть кількість мов програмування (K): "))
    languages = []
    for i in range(K):
        lang = input(f"Введіть назву мови {i+1}: ")
        languages.append(lang)
    series_langs = pd.Series(languages, index=range(1, K+1))
    print("\nСтворено Series:")
    print(series_langs)
    print("-" * 50)

def task2():
    global df_grades
    K = int(input("Введіть кількість студентів (K): "))
    data = {}
    print("Введіть назви дисциплін (для завершення введіть порожній рядок):")
    while True:
        subject = input("Назва дисципліни: ")
        if not subject:
            break
        grades = []
        print(f"Введіть {K} оцінок для {subject}:")
        for i in range(K):
            grade = float(input(f"Оцінка студента {i+1}: "))
            grades.append(grade)
        data[subject] = grades
    
    df_grades = pd.DataFrame(data)
    print("\nСтворено DataFrame:")
    print(df_grades)
    print("-" * 50)

def task3():
    global prices
    print("Створення Series з цінами на товари:")
    n = int(input("Скільки товарів додати? "))
    items = []
    price_list = []
    for i in range(n):
        item = input(f"Назва товару {i+1}: ")
        price = float(input(f"Ціна {item}: "))
        items.append(item)
        price_list.append(price)
    
    prices = pd.Series(price_list, index=items)
    print("\nСтворено Series:")
    print(prices)
    
    # Виведення за міткою
    label = input("\nВведіть текстову мітку для пошуку: ")
    if label in prices.index:
        print(f"Значення за міткою '{label}': {prices[label]}")
    else:
        print("Такої мітки не знайдено")
    
    # Виведення за числовим індексом
    try:
        idx = int(input("Введіть числовий індекс (0-based): "))
        if 0 <= idx < len(prices):
            print(f"Значення за індексом {idx}: {prices.iloc[idx]}")
        else:
            print("Індекс поза межами")
    except:
        print("Невірний формат індексу")
    print("-" * 50)

def task4():
    global df_edu
    filename = input("Введіть ім'я файлу (наприклад, education.csv): ")
    
    # Якщо файл не існує, створюємо тестовий
    if not os.path.exists(filename):
        print(f"Файл {filename} не знайдено. Створюємо тестовий файл...")
        test_data = {
            'Студент': ['Іван', 'Марія', 'Петро', 'Олена', 'Андрій'],
            'Вік': [20, 21, 22, 20, 23],
            'Середній бал': [85.5, 92.3, 78.9, 88.4, 91.2]
        }
        df_edu = pd.DataFrame(test_data)
        df_edu.to_csv(filename, index=False)
        print(f"Створено тестовий файл {filename}")
    
    df_edu = pd.read_csv(filename)
    print(f"\nФайл {filename} завантажено!")
    print(f"Кількість рядків: {df_edu.shape[0]}")
    print(f"Кількість стовпців: {df_edu.shape[1]}")
    print("\nПерші 5 рядків даних:")
    print(df_edu.head())
    print("-" * 50)

def task5():
    global df_grades
    if df_grades is None:
        print("Спочатку виконайте завдання 2 (створіть DataFrame з оцінками)!")
        return
    
    K = int(input("Введіть кількість перших рядків (K): "))
    L = int(input("Введіть кількість останніх рядків (L): "))
    
    print(f"\nПерші {K} рядків:")
    print(df_grades.head(K))
    print(f"\nОстанні {L} рядків:")
    print(df_grades.tail(L))
    print("-" * 50)

def task6():
    global df_grades
    if df_grades is None:
        print("Спочатку виконайте завдання 2 (створіть DataFrame з оцінками)!")
        return
    
    print("Середній бал для кожної дисципліни:")
    for column in df_grades.columns:
        print(f"{column}: {df_grades[column].mean():.2f}")
    print("-" * 50)

def task7():
    global products
    n = int(input("Скільки товарів додати? "))
    product_names = []
    product_prices = []
    
    for i in range(n):
        name = input(f"Назва товару {i+1}: ")
        price = float(input(f"Ціна товару '{name}': "))
        product_names.append(name)
        product_prices.append(price)
    
    products = pd.DataFrame({'Товар': product_names, 'Ціна': product_prices})
    print("\nОригінальна таблиця:")
    print(products)
    
    products_sorted = products.sort_values(by='Ціна')
    print("\nТаблиця, відсортована за ціною (зростання):")
    print(products_sorted)
    print("-" * 50)

def task8():
    global fishing_log
    print("Створення журналу риболовлі за літо (червень, липень, серпень)")
    
    months = ['Червень', 'Липень', 'Серпень']
    data_list = []
    
    for month in months:
        print(f"\n--- {month} ---")
        for i in range(2):  # 2 записи на місяць
            water_body = input(f"  Назва водойми для запису {i+1}: ")
            fish_count = int(input(f"  Кількість пійманої риби: "))
            data_list.append({'Місяць': month, 'Водойма': water_body, 'Кількість риби': fish_count})
    
    # Створення DataFrame з MultiIndex
    df_temp = pd.DataFrame(data_list)
    fishing_log = df_temp.set_index(['Місяць', 'Водойма'])
    
    print("\nЖурнал риболовлі створено!")
    print(fishing_log)
    
    # Виведення перших K записів
    K = int(input("\nВведіть K для виведення перших K записів: "))
    print(f"\nПерші {K} записів:")
    print(fishing_log.head(K))
    
    # Статистика
    print("\nЗагальні статистичні показники вилову за все літо:")
    print(f"Середнє: {fishing_log['Кількість риби'].mean():.2f}")
    print(f"Мінімум: {fishing_log['Кількість риби'].min()}")
    print(f"Максимум: {fishing_log['Кількість риби'].max()}")
    
    # Сума за конкретний місяць
    month = input("\nВведіть місяць (Червень/Липень/Серпень) для підрахунку суми: ")
    if month in fishing_log.index.get_level_values('Місяць'):
        total = fishing_log.loc[month]['Кількість риби'].sum()
        print(f"Сумарна кількість риби за {month}: {total}")
    else:
        print("Місяць не знайдено")
    print("-" * 50)

def show_all_data():
    """Функція для перегляду всіх створених даних"""
    print("\n" + "="*50)
    print("ВСІ СТВОРЕНІ ДАНІ:")
    print("="*50)
    
    if series_langs is not None:
        print("\n1. Мови програмування (Series):")
        print(series_langs)
    
    if df_grades is not None:
        print("\n2. Оцінки студентів (DataFrame):")
        print(df_grades)
    
    if prices is not None:
        print("\n3. Ціни на товари (Series):")
        print(prices)
    
    if df_edu is not None:
        print("\n4. Дані з education.csv:")
        print(df_edu)
    
    if products is not None:
        print("\n5. Товари та ціни:")
        print(products)
    
    if fishing_log is not None:
        print("\n6. Журнал риболовлі:")
        print(fishing_log)
    
    if all(v is None for v in [series_langs, df_grades, prices, df_edu, products, fishing_log]):
        print("Жодних даних ще не створено!")
    print("-"*50)

def main_menu():
    while True:
        print("\n" + "="*50)
        print("ЛАБОРАТОРНА РОБОТА: БІБЛІОТЕКА PANDAS")
        print("="*50)
        print("1. Завдання 1 - Створити Series з мовами програмування")
        print("2. Завдання 2 - Створити DataFrame з оцінками студентів")
        print("3. Завдання 3 - Робота з Series (доступ за міткою/індексом)")
        print("4. Завдання 4 - Завантажити дані з education.csv")
        print("5. Завдання 5 - Вивести перші K та останні L рядків DataFrame")
        print("6. Завдання 6 - Обчислити середній бал для кожної дисципліни")
        print("7. Завдання 7 - Створити та відсортувати таблицю товарів")
        print("8. Завдання 8 - Створити журнал риболовлі (MultiIndex)")
        print("9. Показати всі створені дані")
        print("0. Вихід")
        print("-"*50)
        
        choice = input("Ваш вибір: ")
        
        if choice == '1':
            task1()
        elif choice == '2':
            task2()
        elif choice == '3':
            task3()
        elif choice == '4':
            task4()
        elif choice == '5':
            task5()
        elif choice == '6':
            task6()
        elif choice == '7':
            task7()
        elif choice == '8':
            task8()
        elif choice == '9':
            show_all_data()
        elif choice == '0':
            print("До побачення!")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")
        
        input("\nНатисніть Enter, щоб продовжити...")

# Запуск програми
if __name__ == "__main__":
    main_menu()