import csv
import random
from datetime import datetime
from faker import Faker

def main():
    fake = Faker(locale='uk_UA')
    
    # Словники по батькові (не менше 20)
    patronymics_male = [
        "Іванович", "Петрович", "Сергійович", "Олександрович", "Миколайович", 
        "Васильович", "Володимирович", "Анатолійович", "Вікторович", "Михайлович", 
        "Андрійович", "Юрійович", "Олексійович", "Дмитрович", "Віталійович", 
        "Степанович", "Григорович", "Богданович", "Тарасович", "Романович", "Павлович"
    ]
    
    patronymics_female = [
        "Іванівна", "Петрівна", "Сергіївна", "Олександрівна", "Миколаївна", 
        "Василівна", "Володимирівна", "Анатоліївна", "Вікторівна", "Михайлівна", 
        "Андріївна", "Юріївна", "Олексіївна", "Дмитрівна", "Віталіївна", 
        "Степанівна", "Григорівна", "Богданівна", "Тарасівна", "Романівна", "Павлівна"
    ]

    records = []
    
    # Генеруємо 200 жінок (40%)
    for _ in range(200):
        records.append({
            "Прізвище": fake.last_name_female(),
            "Ім’я": fake.first_name_female(),
            "По батькові": random.choice(patronymics_female),
            "Стать": "Жіноча",
            "Дата народження": fake.date_between_dates(date_start=datetime(1946, 1, 1), date_end=datetime(2011, 12, 31)).strftime("%Y-%m-%d"),
            "Посада": fake.job(),
            "Місто проживання": fake.city(),
            "Адреса проживання": fake.address().replace('\n', ', '),
            "Телефон": fake.phone_number(),
            "Email": fake.email()
        })

    # Генеруємо 300 чоловіків (60%)
    for _ in range(300):
        records.append({
            "Прізвище": fake.last_name_male(),
            "Ім’я": fake.first_name_male(),
            "По батькові": random.choice(patronymics_male),
            "Стать": "Чоловіча",
            "Дата народження": fake.date_between_dates(date_start=datetime(1946, 1, 1), date_end=datetime(2011, 12, 31)).strftime("%Y-%m-%d"),
            "Посада": fake.job(),
            "Місто проживання": fake.city(),
            "Адреса проживання": fake.address().replace('\n', ', '),
            "Телефон": fake.phone_number(),
            "Email": fake.email()
        })

    # Перемішуємо список у довільному порядку
    random.shuffle(records)

    # Записуємо у CSV
    filename = "employees.csv"
    fieldnames = ["Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження", "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"]
    
    try:
        with open(filename, mode="w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)
        print("Ok. Файл employees.csv успішно згенеровано!")
    except Exception as e:
        print(f"Помилка створення файлу: {e}")

if __name__ == "__main__":
    main()