# Лабораторная работа №4. Основы SQL. Работа с SQLite

<div align="center">

**Предмет:** Введение в Backend-разработку  
**Студент:** Кулябцев Б.М.  
**Группа:** ПИЖ-б-о-25-2  
**Вариант:** 5 — фильмы (`movies`) и режиссёры (`directors`)  
**Уровень сложности:** продвинутый  
**Технологии:** Python, SQLite (`sqlite3`), DB Browser for SQLite

</div>

---

## 📑 Содержание

- [Лабораторная работа №4. Основы SQL. Работа с SQLite](#лабораторная-работа-4-основы-sql-работа-с-sqlite)
  - [📑 Содержание](#-содержание)
  - [🎯 Цель работы](#-цель-работы)
  - [📚 Теоретическое обоснование](#-теоретическое-обоснование)
  - [🗂 Структура проекта и запуск](#-структура-проекта-и-запуск)
    - [Открытие готовой базы данных](#открытие-готовой-базы-данных)
    - [Запуск Python-скрипта](#запуск-python-скрипта)
  - [🧪 Выполнение практического примера](#-выполнение-практического-примера)
    - [Создание таблиц](#создание-таблиц)
    - [Добавление данных](#добавление-данных)
    - [Первичная проверка таблиц](#первичная-проверка-таблиц)
  - [🧩 Выполнение индивидуального задания](#-выполнение-индивидуального-задания)
    - [Базовые операции CRUD](#базовые-операции-crud)
    - [Сортировка и пагинация](#сортировка-и-пагинация)
    - [Поиск и фильтрация](#поиск-и-фильтрация)
    - [Агрегатные функции и группировка](#агрегатные-функции-и-группировка)
    - [Объединение таблиц: INNER JOIN и LEFT JOIN](#объединение-таблиц-inner-join-и-left-join)
    - [GROUP BY и HAVING](#group-by-и-having)
    - [Подзапрос](#подзапрос)
    - [Транзакции](#транзакции)
    - [Индексы](#индексы)
    - [Таблица соответствия требованиям](#таблица-соответствия-требованиям)
  - [📸 Результаты выполнения SQL-запросов](#-результаты-выполнения-sql-запросов)
  - [🐍 Работа с базой данных из Python](#-работа-с-базой-данных-из-python)
  - [❓ Ответы на контрольные вопросы](#-ответы-на-контрольные-вопросы)
  - [📝 Вывод](#-вывод)
  - [📚 Список использованных источников](#-список-использованных-источников)

---

## 🎯 Цель работы

Освоить основные операции языка SQL и научиться применять их для работы с реляционной базой данных SQLite. На практике создать таблицы, заполнить их данными, выполнять выборку, фильтрацию, сортировку, обновление и удаление записей. Для продвинутого уровня изучить связи между таблицами, объединение данных с помощью `JOIN`, группировку, подзапросы, транзакции и индексы.

## 📚 Теоретическое обоснование

**SQL (Structured Query Language)** — язык структурированных запросов для работы с реляционными базами данных. Команды `CREATE TABLE` относятся к DDL и позволяют создавать структуру таблиц. Команды `INSERT`, `SELECT`, `UPDATE` и `DELETE` используются для добавления, чтения, изменения и удаления записей. Условия `WHERE`, сортировка `ORDER BY` и ограничение `LIMIT` помогают получать только нужные данные.

**SQLite** — встроенная реляционная СУБД, которая хранит базу данных в одном файле и не требует отдельного сервера. В Python для работы с SQLite используется стандартный модуль `sqlite3`. Для просмотра таблиц и ручного выполнения запросов можно применять графическую программу DB Browser for SQLite.

В реляционной базе первичный ключ (`PRIMARY KEY`) однозначно определяет запись, а внешний ключ (`FOREIGN KEY`) связывает таблицы. `INNER JOIN` возвращает совпадающие записи, `LEFT JOIN` сохраняет все записи левой таблицы. `GROUP BY` формирует группы, `HAVING` фильтрует группы, а подзапрос позволяет использовать результат одного запроса внутри другого. Транзакция объединяет операции: `COMMIT` сохраняет изменения, `ROLLBACK` отменяет их. Индекс создаётся для ускорения поиска по столбцу.

## 🗂 Структура проекта и запуск

```text
Lab4_SQLite_Variant5/
├── lab4.db                 # готовая база SQLite с таблицами и данными
├── init_db.sql             # создание таблиц, заполнение и индексы
├── db.py                   # пример подключения и SQL-запросов из Python
├── README.md               # отчёт по лабораторной работе
├── run_output.txt          # пример вывода db.py
└── screenshots/            # скриншоты результатов SQL-запросов
    ├── 01_tables_and_data.png
    ├── 02_crud.png
    ├── 03_sorting_pagination.png
    ├── 04_filtering.png
    ├── 05_aggregates_group_by.png
    ├── 06_joins_having_subquery.png
    ├── 07_transactions.png
    └── 08_indexes.png
```

### Открытие готовой базы данных

1. Запустите DB Browser for SQLite.
2. Нажмите **Open Database**.
3. Выберите файл `lab4.db` из этой папки.
4. На вкладке **Browse Data** выберите таблицу `movies` или `directors`.
5. Для выполнения SQL откройте вкладку **Execute SQL**.

Файл `lab4.db` уже содержит таблицы и начальные записи. Повторно создавать базу вручную не требуется.

### Запуск Python-скрипта

Откройте папку проекта в Visual Studio Code и выполните в терминале:

```powershell
python db.py
```

Используется встроенный модуль `sqlite3`, поэтому устанавливать дополнительные Python-библиотеки не нужно. Если база была случайно удалена, её можно восстановить, запустив `python db.py` или выполнив содержимое `init_db.sql` в DB Browser.

## 🧪 Выполнение практического примера

В проекте используется база данных `lab4.db`. В ней созданы две таблицы:

- `directors` — режиссёры: идентификатор, имя и год рождения;
- `movies` — фильмы: идентификатор, название, год выпуска и идентификатор режиссёра.

Связь один-ко-многим: один режиссёр может быть связан с несколькими фильмами. В таблице `movies` поле `director_id` ссылается на `directors.id`.

### Создание таблиц

Команды находятся в отдельном файле `init_db.sql`:

```sql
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
```

### Добавление данных

В `init_db.sql` добавлены пять режиссёров и девять фильмов. Например:

```sql
INSERT INTO directors (id, name, birth_year) VALUES
(1, 'Christopher Nolan', 1970),
(2, 'Steven Spielberg', 1946),
(3, 'Quentin Tarantino', 1963),
(4, 'Martin Scorsese', 1942),
(5, 'James Cameron', 1954);

INSERT INTO movies (id, title, year, director_id) VALUES
(1, 'Inception', 2010, 1),
(2, 'Interstellar', 2014, 1),
(3, 'The Dark Knight', 2008, 1),
(4, 'Jurassic Park', 1993, 2),
(5, 'Pulp Fiction', 1994, 3),
(6, 'Django Unchained', 2012, 3),
(7, 'The Wolf of Wall Street', 2013, 4),
(8, 'Titanic', 1997, 5),
(9, 'Avatar', 2009, 5);
```

### Первичная проверка таблиц

```sql
SELECT * FROM directors;
SELECT * FROM movies;
```

**Скриншот 1. Просмотр таблиц и исходных данных**

![Таблицы directors и movies](screenshots/01_tables_and_data.png)



## 🧩 Выполнение индивидуального задания

Вариант 5 — фильмы и режиссёры. В методичке задана связь `movie.director_id → director.id`. В проекте она реализована таблицами `movies` и `directors` с внешним ключом `FOREIGN KEY`.

### Базовые операции CRUD

```sql
-- Добавление записи
INSERT INTO movies (title, year, director_id)
VALUES ('Tenet', 2020, 1);

-- Просмотр всех фильмов
SELECT * FROM movies;

-- Выборка фильмов после 2010 года
SELECT * FROM movies
WHERE year > 2010;

-- Изменение года выпуска
UPDATE movies
SET year = 2021
WHERE title = 'Tenet';

-- Удаление тестовой записи
DELETE FROM movies
WHERE title = 'Tenet';
```

**Скриншот 2. Выполнение CRUD-операций**

![CRUD: добавление, просмотр, изменение и удаление записей](screenshots/02_crud.png)

### Сортировка и пагинация

```sql
-- Сортировка по названию по возрастанию
SELECT * FROM movies ORDER BY title ASC;

-- Сортировка по году от новых к старым
SELECT * FROM movies ORDER BY year DESC;

-- Первая страница: первые три записи
SELECT * FROM movies ORDER BY id LIMIT 3 OFFSET 0;

-- Вторая страница: следующие три записи
SELECT * FROM movies ORDER BY id LIMIT 3 OFFSET 3;
```

**Скриншот 3. Сортировка и постраничный вывод**

![ORDER BY, LIMIT и OFFSET](screenshots/03_sorting_pagination.png)

### Поиск и фильтрация

```sql
-- Поиск слова в названии
SELECT * FROM movies WHERE title LIKE '%Dark%';

-- Фильмы, выпущенные в указанном диапазоне лет
SELECT * FROM movies WHERE year BETWEEN 2000 AND 2015;

-- Фильмы, выпущенные в одном из указанных годов
SELECT * FROM movies WHERE year IN (1994, 2010, 2014);
```

**Скриншот 4. Поиск и фильтрация данных**

![LIKE, BETWEEN и IN](screenshots/04_filtering.png)

### Агрегатные функции и группировка

```sql
-- Количество, средний, минимальный, максимальный и суммарный год
SELECT
    COUNT(*) AS total_movies,
    AVG(year) AS average_year,
    MIN(year) AS oldest_year,
    MAX(year) AS newest_year,
    SUM(year) AS sum_of_years
FROM movies;

-- Количество фильмов у каждого режиссёра
SELECT directors.name, COUNT(movies.id) AS movie_count
FROM directors
LEFT JOIN movies ON directors.id = movies.director_id
GROUP BY directors.id;
```

**Скриншот 5. Агрегатные функции и группировка**

![Агрегатные функции и GROUP BY](screenshots/05_aggregates_group_by.png)

### Объединение таблиц: INNER JOIN и LEFT JOIN

```sql
-- INNER JOIN: фильмы, для которых найден режиссёр
SELECT movies.title, movies.year, directors.name
FROM movies
INNER JOIN directors ON movies.director_id = directors.id;

-- LEFT JOIN: все режиссёры, даже если у них пока нет фильмов
SELECT directors.name, movies.title
FROM directors
LEFT JOIN movies ON directors.id = movies.director_id;
```

### GROUP BY и HAVING

```sql
-- Оставить режиссёров, у которых два или более фильмов
SELECT directors.name, COUNT(movies.id) AS movie_count
FROM directors
INNER JOIN movies ON directors.id = movies.director_id
GROUP BY directors.id
HAVING COUNT(movies.id) >= 2;
```

### Подзапрос

```sql
-- Фильмы, год выпуска которых больше среднего года выпуска всех фильмов
SELECT title, year
FROM movies
WHERE year > (SELECT AVG(year) FROM movies);
```

**Скриншот 6. JOIN, HAVING и подзапрос**

![INNER JOIN, LEFT JOIN, HAVING и подзапрос](screenshots/06_joins_having_subquery.png)

### Транзакции

Сначала проверяется отмена изменений:

```sql
BEGIN TRANSACTION;

INSERT INTO movies (title, year, director_id)
VALUES ('Temporary Movie', 2025, 1);

SELECT * FROM movies
WHERE title = 'Temporary Movie';

ROLLBACK;

SELECT * FROM movies
WHERE title = 'Temporary Movie';
```

После `ROLLBACK` временная запись должна отсутствовать.

Затем проверяется фиксация изменений:

```sql
BEGIN TRANSACTION;

INSERT INTO movies (title, year, director_id)
VALUES ('Committed Movie', 2024, 1);

COMMIT;

SELECT * FROM movies
WHERE title = 'Committed Movie';
```

**Скриншот 7. Проверка транзакций**

![Транзакции COMMIT и ROLLBACK](screenshots/07_transactions.png)

После `COMMIT` запись остаётся в таблице. Для возвращения исходного набора данных можно удалить тестовую строку:

```sql
DELETE FROM movies WHERE title = 'Committed Movie';
```

### Индексы

```sql
-- Индекс по году выпуска
CREATE INDEX IF NOT EXISTS idx_movies_year
ON movies(year);

-- Индекс по внешнему ключу режиссёра
CREATE INDEX IF NOT EXISTS idx_movies_director_id
ON movies(director_id);
```

Проверить созданные индексы можно командой:

```sql
PRAGMA index_list('movies');
```

**Скриншот 8. Создание и проверка индексов**

![Индексы таблицы movies](screenshots/08_indexes.png)

### Таблица соответствия требованиям

| Требование продвинутого уровня | Реализация |
|---|---|
| Вторая таблица и связь один-ко-многим | `directors`, `movies`, `FOREIGN KEY` |
| CRUD | `INSERT`, `SELECT`, `UPDATE`, `DELETE` |
| Сортировка и пагинация | `ORDER BY`, `LIMIT`, `OFFSET` |
| Поиск и фильтрация | `LIKE`, `BETWEEN`, `IN` |
| Агрегатные функции | `COUNT`, `AVG`, `MIN`, `MAX`, `SUM` |
| Группировка | `GROUP BY` |
| Объединение таблиц | `INNER JOIN`, `LEFT JOIN` |
| Фильтр групп | `HAVING` |
| Подзапрос | `SELECT` внутри `WHERE` |
| Транзакции | `BEGIN`, `COMMIT`, `ROLLBACK` |
| Индекс | `CREATE INDEX` |
| Скрипт инициализации | `init_db.sql` |

## 📸 Результаты выполнения SQL-запросов

Скриншоты вставлены в соответствующие разделы отчёта с помощью Markdown-ссылок на изображения из папки `screenshots`. После выполнения запросов сохраните свои снимки экрана под указанными именами — изображения автоматически отобразятся в README при открытии проекта в VS Code или GitHub.

| Имя файла | Что должно быть видно |
|---|---|
| `01_tables_and_data.png` | Содержимое таблиц `directors` и `movies` |
| `02_crud.png` | Выполнение INSERT, SELECT, UPDATE и DELETE |
| `03_sorting_pagination.png` | ORDER BY ASC/DESC и LIMIT/OFFSET |
| `04_filtering.png` | Результаты LIKE, BETWEEN и IN |
| `05_aggregates_group_by.png` | Агрегатные функции и GROUP BY |
| `06_joins_having_subquery.png` | INNER JOIN, LEFT JOIN, HAVING и подзапрос |
| `07_transactions.png` | Проверка ROLLBACK и COMMIT |
| `08_indexes.png` | Создание индексов и результат PRAGMA index_list |



---

## 🐍 Работа с базой данных из Python

Файл `db.py` показывает подключение к SQLite через `sqlite3`, выполнение `init_db.sql` и несколько запросов с выводом результатов в консоль. Соединение открывается через `sqlite3.connect()`. Конструкция `with connect() as connection` позволяет корректно завершить транзакцию при выходе из блока.

Для запуска:

```powershell
python db.py
```

## ❓ Ответы на контрольные вопросы

**1. Что такое SQL?**  
SQL — язык структурированных запросов, предназначенный для создания структуры реляционной базы данных и выполнения операций над её данными.

**2. Что такое SQLite и чем она отличается от PostgreSQL?**  
SQLite — встроенная СУБД, хранящая базу в одном файле и не требующая отдельного сервера. PostgreSQL работает как отдельный сервер базы данных и предоставляет более широкие возможности для многопользовательских и серверных систем.

**3. Что такое первичный ключ?**  
Первичный ключ (`PRIMARY KEY`) — столбец или набор столбцов, однозначно определяющий каждую запись таблицы. Его значения не должны повторяться.

**4. Для чего нужен внешний ключ?**  
Внешний ключ (`FOREIGN KEY`) связывает запись одной таблицы с записью другой и помогает поддерживать ссылочную целостность. В данной работе `movies.director_id` ссылается на `directors.id`.

**5. Чем отличаются INNER JOIN и LEFT JOIN?**  
`INNER JOIN` возвращает только строки, для которых есть совпадение в обеих таблицах. `LEFT JOIN` возвращает все строки левой таблицы, даже если соответствующая запись справа отсутствует; поля правой таблицы в таком случае будут `NULL`.

**6. Для чего используются GROUP BY и HAVING?**  
`GROUP BY` объединяет строки с одинаковыми значениями в группы. `HAVING` задаёт условие для уже сформированных групп, например оставляет режиссёров, у которых не менее двух фильмов.

**7. Что такое подзапрос?**  
Подзапрос — SQL-запрос, вложенный в другой запрос. В этой работе подзапрос вычисляет средний год выпуска, после чего внешний запрос выбирает фильмы новее среднего значения.

**8. Что такое транзакция? Чем отличаются COMMIT и ROLLBACK?**  
Транзакция объединяет несколько операций в одну логическую единицу. `COMMIT` фиксирует изменения, а `ROLLBACK` отменяет изменения текущей транзакции.

**9. Что такое индекс?**  
Индекс — дополнительная структура данных, которая может ускорить поиск и сортировку по выбранному столбцу. Индексы требуют дополнительного места и могут замедлять изменение данных, поскольку их тоже нужно обновлять.

**10. Для чего нужен файл init_db.sql?**  
Это SQL-скрипт инициализации базы данных. Он позволяет повторяемо создать таблицы, связи, индексы и заполнить базу начальными данными.

## 📝 Вывод

В ходе лабораторной работы была создана реляционная база данных SQLite для хранения информации о фильмах и режиссёрах. Были освоены операции добавления, чтения, изменения и удаления данных, фильтрация, сортировка, пагинация и агрегатные функции. Для продвинутого уровня реализована связь таблиц через внешний ключ, выполнены запросы `INNER JOIN` и `LEFT JOIN`, группировка с `HAVING`, подзапрос, транзакции и создание индексов. Дополнительно рассмотрена работа с SQLite из Python с помощью стандартного модуля `sqlite3`.

## 📚 Список использованных источников

1. Методические материалы к лабораторной работе №4 «Основы SQL. Работа с SQLite».
2. [Официальная документация SQLite](https://www.sqlite.org/docs.html).
3. [SQLite SQL Language](https://www.sqlite.org/lang.html).
4. [Документация Python — модуль sqlite3](https://docs.python.org/3/library/sqlite3.html).
5. [DB Browser for SQLite](https://sqlitebrowser.org/).
