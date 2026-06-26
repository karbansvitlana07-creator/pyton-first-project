import pandas as pd
import numpy as np
import datetime

# 1. Генерація реалістичних даних (або завантаження з CSV)
def generate_data():
    regions = ['Київська', 'Харківська', 'Дніпропетровська', 'Одеська', 'Львівська']
    data = {
        'Дата': pd.date_range(end=datetime.datetime.now(), periods=30, freq='D'),
        'Київська': np.random.poisson(3, 30),
        'Харківська': np.random.poisson(7, 30),
        'Дніпропетровська': np.random.poisson(5, 30),
        'Одеська': np.random.poisson(4, 30),
        'Львівська': np.random.poisson(2, 30)
    }
    return pd.DataFrame(data)

# 2. Модуль аналізу та виявлення аномалій
def run_full_analysis(df):
    print("--- ОБОРОННИЙ ЗВІТ: АНАЛІЗ ЧАСОВИХ РЯДІВ ---")
    
    # Виявлення критичних днів (Спецсигнал)
    df['Mean_Alerts'] = df.iloc[:, 1:].mean(axis=1)
    threshold = df['Mean_Alerts'].mean() + (2 * df['Mean_Alerts'].std())
    
    anomalies = df[df['Mean_Alerts'] > threshold]
    
    # Збереження результатів для Excel (для побудови карт)
    df.to_csv("analysis_results.csv", index=False)
    
    print(f"Аналіз завершено. Знайдено {len(anomalies)} аномальних днів.")
    print("Дані для теплової карти збережено у 'analysis_results.csv'.")
    
    # Вивід пріоритетів
    print("\nПріоритетні області за середньою інтенсивністю:")
    print(df.iloc[:, 1:6].mean().sort_values(ascending=False))

# 3. Запуск
df = generate_data()
run_full_analysis(df)
