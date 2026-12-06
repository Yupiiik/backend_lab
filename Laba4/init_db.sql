-- Лабораторная работа №4
-- Вариант 5: фильмы и режиссёры
-- Связь один-ко-многим: movies.director_id -> directors.id

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS directors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    birth_year INTEGER
);

CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    year INTEGER NOT NULL,
    director_id INTEGER NOT NULL,
    FOREIGN KEY (director_id) REFERENCES directors(id)
);

-- Начальные данные. INSERT OR IGNORE не создаёт дубликаты при повторном запуске.
INSERT OR IGNORE INTO directors (id, name, birth_year) VALUES
    (1, 'Christopher Nolan', 1970),
    (2, 'Steven Spielberg', 1946),
    (3, 'Quentin Tarantino', 1963),
    (4, 'Martin Scorsese', 1942),
    (5, 'James Cameron', 1954);

INSERT OR IGNORE INTO movies (id, title, year, director_id) VALUES
    (1, 'Inception', 2010, 1),
    (2, 'Interstellar', 2014, 1),
    (3, 'The Dark Knight', 2008, 1),
    (4, 'Jurassic Park', 1993, 2),
    (5, 'Pulp Fiction', 1994, 3),
    (6, 'Django Unchained', 2012, 3),
    (7, 'The Wolf of Wall Street', 2013, 4),
    (8, 'Titanic', 1997, 5),
    (9, 'Avatar', 2009, 5);

CREATE INDEX IF NOT EXISTS idx_movies_year ON movies(year);
CREATE INDEX IF NOT EXISTS idx_movies_director_id ON movies(director_id);
