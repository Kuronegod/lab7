import pandas as pd
from datetime import datetime

def calculate_age(born):
    born_date = datetime.strptime(born, "%Y-%m-%d")
    today = datetime.today()
    # Вираховуємо повні роки
    return today.year - born_date.year - ((today.month, today.day) < (born_date.month, born_date.day))

def create_sheet_data(df, min_age, max_age=None):
    if max_age:
        filtered_df = df[(df['Вік'] >= min_age) & (df['Вік'] <= max_age)].copy()
    else:
        filtered_df = df[df['Вік'] > min_age].copy()
    
    # Залишаємо лише потрібні колонки
    result_df = filtered_df[['Прізвище', 'Ім’я', 'По батькові', 'Дата народження', 'Вік']].copy()
    
    # Робимо нумерацію для колонки №
    result_df.insert(0, '№', range(1, len(result_df) + 1))
    return result_df

def main():
    try:
        df = pd.read_csv('employees.csv', encoding='utf-8')
    except Exception:
        print("Помилка: Відсутність або проблеми при відкритті файлу CSV!")
        return

    try:
        # Додаємо колонку Вік
        df['Вік'] = df['Дата народження'].apply(calculate_age)

        # Створюємо XLSX файл
        with pd.ExcelWriter('employees.xlsx', engine='openpyxl') as writer:
            # Аркуш "all"
            df.to_excel(writer, sheet_name="all", index=False)
            
            # Аркуш "younger_18"
            df_younger_18 = create_sheet_data(df, 0, 17)
            df_younger_18.to_excel(writer, sheet_name="younger_18", index=False)
            
            # Аркуш "18-45"
            df_18_45 = create_sheet_data(df, 18, 45)
            df_18_45.to_excel(writer, sheet_name="18-45", index=False)
            
            # Аркуш "45-70"
            df_45_70 = create_sheet_data(df, 46, 70)
            df_45_70.to_excel(writer, sheet_name="45-70", index=False)
            
            # Аркуш "older_70"
            df_older_70 = create_sheet_data(df, 70, 200) # від 70 і старше
            df_older_70.to_excel(writer, sheet_name="older_70", index=False)
            
        print("Ok")
    except Exception as e:
        print(f"Повідомлення про неможливість створення XLSX файлу. Деталі: {e}")

if __name__ == "__main__":
    main()