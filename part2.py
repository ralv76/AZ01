import pandas as pd
import numpy as np

data = {
    'Имя': ['Аня', 'Боря', 'Вова', 'Гена', 'Даша','Егор', 'Женя', 'Зоя', 'Ира', 'Костя'],
    'Математика': [3,4,5,5,4,4,3,3,5,4],
    'Русский':    [4,4,5,5,4,5,3,3,5,5],
    'Труд':       [5,4,4,5,4,4,3,4,5,4],
    'Физра':      [5,4,4,5,4,4,3,3,3,4],
    'Поведение':  [3,3,5,3,4,4,3,3,5,4]
}

df = pd.DataFrame(data)

print('=== Первые строки ===')
print(df.head())

print('\n=== Средняя оценка по каждому предмету ===')
print(df.mean(numeric_only=True))

print('\n=== Медианная оценка по каждому предмету ===')
print(df.median(numeric_only=True))

print('\n=== Q1 и Q3 для оценок по математике ===')
Q1_math = df['Математика'].quantile(0.25)
Q3_math = df['Математика'].quantile(0.75)
print(f'Q1: {Q1_math}, Q3: {Q3_math}')

print('\n=== IQR для математики ===')
IQR_math = Q3_math - Q1_math
print(f'IQR: {IQR_math}')

print('\n=== Стандартное отклонение по предметам ===')
print(df.std(numeric_only=True))