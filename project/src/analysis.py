import csv
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_data

def analyze():
    data = load_data('data/source.csv')
    
    total_rows = len(data)
    
    city_counts = {"Moscow": 0, "Saint-Petersburg": 0}
    genre_counts = {}
    day_counts = {}
    hours = []
    
    for row in data:
        city = row['City'].strip() if 'City' in row else row.get('  City  ', '').strip()
        if city:
            city_counts[city] = city_counts.get(city, 0) + 1
            
        genre = row['genre'].strip()
        if genre:
            genre_counts[genre] = genre_counts.get(genre, 0) + 1
            
        day = row['Day'].strip()
        if day:
            day_counts[day] = day_counts.get(day, 0) + 1
            
        time_str = row['time'].strip()
        if time_str:
            hour = int(time_str.split(':')[0])
            hours.append(hour)

    hours_array = np.array(hours)
    
    with open('results/answers.txt', 'w', encoding='utf-8') as f:
        f.write(f"1. Строк в файле: {total_rows}\n")
        f.write(f"2. Прослушиваний в Москве: {city_counts.get('Moscow', 0)}\n")
        f.write(f"   Прослушиваний в СПб: {city_counts.get('Saint-Petersburg', 0)}\n")
        
        top_genre = max(genre_counts, key=genre_counts.get)
        f.write(f"3. Самый популярный жанр: {top_genre} ({genre_counts[top_genre]} раз)\n")
        
        f.write(f"4. Самый активный день: {max(day_counts, key=day_counts.get)}\n")
        
        f.write(f"5. Средний час прослушивания: {hours_array.mean():.2f}\n")
        
        evening = hours_array[hours_array > 18]
        f.write(f"6. Количество прослушиваний вечером (после 18:00): {len(evening)}\n")

    days_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    days_rus = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    day_values = [day_counts.get(d, 0) for d in days_order]
    
    plt.figure(figsize=(8, 4))
    plt.plot(days_rus, day_values, marker='o', color='blue')
    plt.title("Активность прослушивания по дням недели")
    plt.xlabel("День недели")
    plt.ylabel("Количество прослушиваний")
    plt.grid(True)
    plt.savefig('charts/01_by_day.png')
    plt.close()

    sorted_genres = sorted(genre_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    genre_names = [g[0] for g in sorted_genres]
    genre_vals = [g[1] for g in sorted_genres]
    
    plt.figure(figsize=(10, 5))
    plt.bar(genre_names, genre_vals, color='green')
    plt.title("Топ-10 музыкальных жанров")
    plt.xlabel("Жанр")
    plt.ylabel("Количество треков")
    plt.xticks(rotation=45)
    plt.savefig('charts/02_top_genres.png')
    plt.close()

    plt.figure(figsize=(8, 4))
    plt.hist(hours_array, bins=24, color='orange', edgecolor='black')
    plt.title("Распределение прослушиваний по часам")
    plt.xlabel("Час суток")
    plt.ylabel("Количество")
    plt.savefig('charts/03_hours_hist.png')
    plt.close()

    moscow_hours = [int(row['time'].split(':')[0]) for row in data if row['City'].strip() == 'Moscow']
    spb_hours = [int(row['time'].split(':')[0]) for row in data if row['City'].strip() == 'Saint-Petersburg']
    
    plt.figure(figsize=(8, 4))
    plt.scatter(moscow_hours, [1]*len(moscow_hours), alpha=0.1, label='Москва', color='red')
    plt.scatter(spb_hours, [2]*len(spb_hours), alpha=0.1, label='СПб', color='blue')
    plt.title("Сравнение времени прослушивания в городах")
    plt.xlabel("Час суток")
    plt.yticks([1, 2], ['Москва', 'СПб'])
    plt.legend()
    plt.savefig('charts/04_city_compare.png')
    plt.close()

    print("Анализ завершен! Проверь папки results и charts.")

if __name__ == "__main__":
    analyze()
