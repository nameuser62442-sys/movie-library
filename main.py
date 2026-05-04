from tkinter import *
from tkinter import messagebox
import json
import os

# ------------------- Класс приложения -------------------
class MovieLibrary:
    def __init__(self, window):
        self.window = window
        self.window.title("Movie Library - Личная кинотека")
        self.window.geometry("900x600")
        self.window.configure(bg="#2c3e50")

        self.movies = []  # список фильмов (словарей)
        self.filtered_movies = []

        self.load_from_json()  # загрузка при старте

        # === Поля ввода ===
        Label(window, text="Название:", font="Arial 12", bg="#2c3e50", fg="white").pack(pady=2)
        self.title_entry = Entry(window, width=40)
        self.title_entry.pack()

        Label(window, text="Жанр:", font="Arial 12", bg="#2c3e50", fg="white").pack(pady=2)
        self.genre_entry = Entry(window, width=40)
        self.genre_entry.pack()

        Label(window, text="Год выпуска:", font="Arial 12", bg="#2c3e50", fg="white").pack(pady=2)
        self.year_entry = Entry(window, width=40)
        self.year_entry.pack()

        Label(window, text="Рейтинг (0-10):", font="Arial 12", bg="#2c3e50", fg="white").pack(pady=2)
        self.rating_entry = Entry(window, width=40)
        self.rating_entry.pack()

        Button(window, text="Добавить фильм", command=self.add_movie, bg="#27ae60", fg="white", font="Arial 10 bold").pack(pady=10)

        # === Фильтры ===
        Label(window, text="Фильтр по жанру:", font="Arial 10", bg="#2c3e50", fg="white").pack()
        self.filter_genre_entry = Entry(window, width=30)
        self.filter_genre_entry.pack()

        Label(window, text="Фильтр по году:", font="Arial 10", bg="#2c3e50", fg="white").pack()
        self.filter_year_entry = Entry(window, width=30)
        self.filter_year_entry.pack()

        Button(window, text="Применить фильтр", command=self.apply_filter, bg="#2980b9", fg="white").pack(pady=5)
        Button(window, text="Сбросить фильтр", command=self.reset_filter, bg="#e67e22", fg="white").pack(pady=5)

        # === Таблица (Listbox) ===
        self.listbox = Listbox(window, width=100, height=15, font="Arial 10")
        self.listbox.pack(pady=10)

        # === Кнопки управления ===
        Button(window, text="Сохранить в JSON", command=self.save_to_json, bg="#f39c12", fg="white").pack(pady=2)
        Button(window, text="Загрузить из JSON", command=self.load_from_json, bg="#8e44ad", fg="white").pack(pady=2)

        self.update_listbox()

    # Валидация и добавление
    def add_movie(self):
        title = self.title_entry.get().strip()
        genre = self.genre_entry.get().strip()
        year = self.year_entry.get().strip()
        rating = self.rating_entry.get().strip()

        if not title or not genre or not year or not rating:
            messagebox.showerror("Ошибка", "Все поля должны быть заполнены!")
            return

        try:
            year = int(year)
        except ValueError:
            messagebox.showerror("Ошибка", "Год должен быть целым числом!")
            return

        try:
            rating = float(rating)
            if rating < 0 or rating > 10:
                raise ValueError
        except ValueError:
            messagebox.showerror("Ошибка", "Рейтинг должен быть числом от 0 до 10!")
            return

        movie = {
            "title": title,
            "genre": genre,
            "year": year,
            "rating": rating
        }
        self.movies.append(movie)
        self.reset_filter()

        # Очистка полей
        self.title_entry.delete(0, END)
        self.genre_entry.delete(0, END)
        self.year_entry.delete(0, END)
        self.rating_entry.delete(0, END)

        messagebox.showinfo("Успех", "Фильм добавлен!")

    # Отображение списка
    def update_listbox(self, movie_list=None):
        self.listbox.delete(0, END)
        if movie_list is None:
            movie_list = self.filtered_movies if self.filtered_movies else self.movies

        for movie in movie_list:
            self.listbox.insert(END, f"{movie['title']} | {movie['genre']} | {movie['year']} | Рейтинг: {movie['rating']}")

    # Фильтрация
    def apply_filter(self):
        genre_filter = self.filter_genre_entry.get().strip().lower()
        year_filter = self.filter_year_entry.get().strip()

        filtered = self.movies[:]

        if genre_filter:
            filtered = [m for m in filtered if genre_filter in m['genre'].lower()]

        if year_filter:
            try:
                year_filter = int(year_filter)
                filtered = [m for m in filtered if m['year'] == year_filter]
            except ValueError:
                messagebox.showerror("Ошибка", "Год для фильтра должен быть числом!")
                return

        self.filtered_movies = filtered
        self.update_listbox(self.filtered_movies)

    def reset_filter(self):
        self.filter_genre_entry.delete(0, END)
        self.filter_year_entry.delete(0, END)
        self.filtered_movies = []
        self.update_listbox(self.movies)

    # JSON
    def save_to_json(self):
        with open("movies.json", "w", encoding="utf-8") as f:
            json.dump(self.movies, f, ensure_ascii=False, indent=4)
        messagebox.showinfo("Сохранено", "Данные сохранены в movies.json")

    def load_from_json(self):
        if os.path.exists("movies.json"):
            with open("movies.json", "r", encoding="utf-8") as f:
                self.movies = json.load(f)
            self.reset_filter()
            messagebox.showinfo("Загружено", "Данные загружены из movies.json")
        else:
            self.movies = []

# ------------------- Запуск -------------------
if __name__ == "__main__":
    root = Tk()
    app = MovieLibrary(root)
    root.mainloop()