import numpy as np
import matplotlib.pyplot as plt

#x=[1,3,5,7,9,4,6]
#y=[1,3,7,5,9,6,6]
#plt.plot(x, y)
#plt.title("Пример простого линейного графика")
#plt.xlabel("x ось")
#plt.ylabel("y ось")
#plt.show()

#data=[1,2,2,3,4,4,4,4,5,5,5,5,5,5,6,6,6]
#plt.hist(data, bins=6)
#plt.xlabel("x ось")
#plt.ylabel("y ось")
#plt.title("Тестовая гистограма")
#plt.show()

#x = [1, 4, 6, 7]
#y = [3, 5, 8, 10]
#plt.scatter(x, y)
#plt.xlabel("ось Х")
#plt.ylabel("ось Y")
#plt.title("Тестовая диаграмма рассеяния")
#plt.show()

#x=np.linspace(-10,10,100)
#y=x**2
#plt.plot(x,y)
#plt.xlabel("X")
#plt.ylabel("Y")
#plt.title("X**2")
#plt.grid(True)
#plt.show()

## Параметры нормального распределения
#№mean = 0 # Среднее значение
#std_dev = 1 # Стандартное отклонение
#num_samples = 1000 # Количество образцов
## Генерация случайных чисел, распределенных по нормальному распределению
#data = np.random.normal(mean, std_dev, num_samples)
## Создание гистограммы
#plt.hist(data, bins=30, edgecolor='black')
#plt.title('Гистограмма нормального распределения')
#plt.xlabel('Значение')
#plt.ylabel('Частота')
#plt.show()

## Генерация двух наборов случайных данных
#x = np.random.rand(50)
#y = np.random.rand(50)
## Построение диаграммы рассеяния
#plt.scatter(x, y)
#plt.title('Диаграмма рассеяния')
#plt.xlabel('X')
#plt.ylabel('Y')
#plt.show()

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def parse_divan_prices():
    prices = []
    
    for page in range(1, 71):
        try:
            if page == 1:
                url = 'https://www.divan.ru/category/divany?sort=4'
            else:
                url = f'https://www.divan.ru/category/divany/page-{page}?sort=4'
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Поиск всех meta тегов с itemprop="price"
            price_tags = soup.find_all('meta', {'itemprop': 'price'})
            
            for tag in price_tags:
                price = int(tag['content'])
                prices.append(price)
            
            print(f'Обработана страница {page}, найдено цен: {len(price_tags)}')
            time.sleep(1)  # Задержка между запросами
            
        except Exception as e:
            print(f'Ошибка на странице {page}: {e}')
            continue
    
    # Создание DataFrame и сохранение в CSV
    df = pd.DataFrame(prices, columns=['Price'])
    df.to_csv('divan_prices.csv', index=False)
    print(f'Сохранено {len(prices)} цен в файл divan_prices.csv')

#parse_divan_prices() # !!! ВЫЗОВ ПАРСИНГА. РАСКОММЕНТИРОВАТЬ

# Загрузка данных
df = pd.read_csv('divan_prices.csv')
# Вычисление средней цены
mean_price = df['Price'].mean()
# Построение гистограммы
plt.hist(df['Price'], bins=30, edgecolor='black', alpha=0.7)
plt.title(f'Гистограмма цен на диваны\nСредняя цена: {mean_price:.0f} руб.')
plt.xlabel('Цена (руб)')
plt.ylabel('Количество')
plt.grid(True, alpha=0.3)
plt.show()
