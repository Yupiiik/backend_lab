"""
Лабораторная работа №4 — SQLite.
Запуск: python db.py
Скрипт создаёт lab4.db рядом с собой, применяет init_db.sql
и показывает примеры основных SQL-запросов.
"""

from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "lab4.db"
SQL_PATH = BASE_DIR / "init_db.sql"


def connect():
    """Открывает соединение и включает проверку внешних ключей."""
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    """Создаёт таблицы и добавляет демонстрационные данные."""
    sql_script = SQL_PATH.read_text(encoding="utf-8")
    with connect() as connection:
        connection.executescript(sql_script)
    print(f"База данных готова: {DB_PATH}")


def show_query(connection, title, sql, parameters=()):
    """Выполняет SELECT и аккуратно выводит заголовок и строки результата."""
    print(f"\n--- {title} ---")
    cursor = connection.execute(sql, parameters)
    columns = [column[0] for column in cursor.description]
    print(" | ".join(columns))
    for row in cursor.fetchall():
        print(" | ".join(str(value) for value in row))


def main():
    initialize_database()

    with connect() as connection:
        show_query(
            connection,
            "Все фильмы с режиссёрами (INNER JOIN)",
            """
            SELECT movies.id, movies.title, movies.year, directors.name
            FROM movies
            INNER JOIN directors ON movies.director_id = directors.id
            ORDER BY movies.id
            """
        )

        show_query(
            connection,
            "Фильмы после 2010 года",
            "SELECT title, year FROM movies WHERE year > ? ORDER BY year",
            (2010,)
        )

        show_query(
            connection,
            "Количество фильмов у каждого режиссёра",
            """
            SELECT directors.name, COUNT(movies.id) AS movie_count
            FROM directors
            LEFT JOIN movies ON directors.id = movies.director_id
            GROUP BY directors.id
            ORDER BY movie_count DESC
            """
        )

        show_query(
            connection,
            "Режиссёры, снявшие не менее двух фильмов (HAVING)",
            """
            SELECT directors.name, COUNT(movies.id) AS movie_count
            FROM directors
            INNER JOIN movies ON directors.id = movies.director_id
            GROUP BY directors.id
            HAVING COUNT(movies.id) >= 2
            """
        )

        show_query(
            connection,
            "Фильмы новее среднего года выпуска (подзапрос)",
            """
            SELECT title, year
            FROM movies
            WHERE year > (SELECT AVG(year) FROM movies)
            ORDER BY year
            """
        )

        show_query(
            connection,
            "Агрегатные функции",
            """
            SELECT COUNT(*) AS total_movies,
                   ROUND(AVG(year), 2) AS average_year,
                   MIN(year) AS oldest_year,
                   MAX(year) AS newest_year,
                   SUM(year) AS sum_of_years
            FROM movies
            """
        )

    print("\nРабота завершена.")


if __name__ == "__main__":
    main()
