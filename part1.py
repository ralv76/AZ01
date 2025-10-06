import pandas as pd

df = pd.read_csv('penguins_size.csv')

print('\n=== df.head ===')
print(df.head())

print('\n=== df.info ===')
print(df.info())

print('\n=== df.describe ===')
print(df.describe())

print('\n=== Средняя ЗП по городу ===')
df = pd.read_csv('dz.csv')
print('\n=== Входные данные: ===')
print(df)
df.dropna(inplace=True)
print('\n=== После удаления строк, где хоть что-то не знаем: ===')
print(df)
print('\n=== Средние ЗП: ===')
print(df.groupby('City')['Salary'].mean())