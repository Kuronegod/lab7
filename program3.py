import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# Налаштування шрифту для правильного відображення української мови на графіках (Windows)
plt.rcParams['font.family'] = 'Segoe UI'

def calculate_age(born):
    born_date = datetime.strptime(born, "%Y-%m-%d")
    today = datetime.today()
    return today.year - born_date.year - ((today.month, today.day) < (born_date.month, born_date.day))

def get_age_category(age):
    if age < 18: return "younger_18"
    elif 18 <= age <= 45: return "18-45"
    elif 45 < age <= 70: return "45-70"
    else: return "older_70"

def main():
    try:
        df = pd.read_csv('employees.csv', encoding='utf-8')
        print("Ok (CSV файл успішно відкрито)")
    except Exception:
        print("Помилка: Відсутність або проблеми при відкритті файлу CSV!")
        return

    # Додаємо колонки Вік і Вікова категорія
    df['Вік'] = df['Дата народження'].apply(calculate_age)
    df['Вікова категорія'] = df['Вік'].apply(get_age_category)

    print("-" * 30)
    # 1. Рахуємо чоловіків і жінок
    gender_counts = df['Стать'].value_counts()
    print("Кількість співробітників за статтю:")
    print(gender_counts.to_string())
    print("-" * 30)

    # 2. Рахуємо за віковими категоріями
    age_counts = df['Вікова категорія'].value_counts()
    print("Кількість співробітників за віковими категоріями:")
    print(age_counts.to_string())
    print("-" * 30)

    # 3. Рахуємо стать у кожній віковій категорії
    gender_age_counts = df.groupby(['Вікова категорія', 'Стать']).size().unstack(fill_value=0)
    print("Кількість співробітників жіночої та чоловічої статі кожної вікової категорії:")
    print(gender_age_counts.to_string())
    print("-" * 30)

    # ПОБУДОВА ДІАГРАМ
    # Графік 1: Стать (Pie chart)
    plt.figure(figsize=(8, 6))
    gender_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#66b3ff', '#ff9999'])
    plt.title('Розподіл співробітників за статтю')
    plt.ylabel('')
    
    # Графік 2: Вікові категорії (Bar chart)
    plt.figure(figsize=(8, 6))
    age_counts.plot(kind='bar', color='skyblue')
    plt.title('Розподіл співробітників за віковими категоріями')
    plt.xlabel('Вікова категорія')
    plt.ylabel('Кількість')
    plt.xticks(rotation=0)

    # Графік 3: Стать по вікових категоріях (Grouped Bar chart)
    gender_age_counts.plot(kind='bar', figsize=(10, 6), color=['#ff9999', '#66b3ff'])
    plt.title('Розподіл статі у вікових категоріях')
    plt.xlabel('Вікова категорія')
    plt.ylabel('Кількість')
    plt.xticks(rotation=0)
    plt.legend(title="Стать")

    # Відображаємо всі графіки
    plt.show()

if __name__ == "__main__":
    main()