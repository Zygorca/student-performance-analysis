# Bookshop SQL Database

A small relational database for an imaginary bookshop, built with SQLite.
It includes a normalized schema, realistic sample data, 10 example business
queries, and a Python runner that builds and queries the database.

> All names, books, orders, and values are fictional.

## What this project demonstrates

- Relational table design with primary keys and foreign keys
- `SELECT`, `WHERE`, `ORDER BY`, and `LIMIT`
- `GROUP BY` with `COUNT`, `SUM`, and `AVG`
- Multi-table `JOIN` queries and `LEFT JOIN`
- A common table expression (`WITH`) and a scalar subquery
- SQLite database access with Python's standard `sqlite3` module

## Database model

```text
customers ──< orders ──< order_items >── books
```

| Table | Stores |
|---|---|
| `customers` | Customer name, city, and join date |
| `books` | Title, author, category, price, and stock |
| `orders` | The customer and date for each order |
| `order_items` | The books in an order, quantity, and price paid |

The `unit_price` column in `order_items` preserves the price used at the time
of purchase, even if the current price in `books` changes later.

## Questions answered

1. Which Technology books are available, ordered by price?
2. Which books are out of stock?
3. How many customers live in each city?
4. What is the total value of each order?
5. Which category generates the most revenue?
6. Who are the top three customers by spend?
7. Which five books sell the most copies?
8. Which customers have never placed an order?
9. What is the revenue for each month?
10. Which orders exceed the average order value?

## Example result

Revenue per category (`Q5`):

| category | copies_sold | revenue |
|---|---:|---:|
| Technology | 6 | 2194.00 |
| Art | 6 | 1710.00 |
| History | 5 | 1525.00 |
| Cooking | 5 | 1285.00 |
| Fiction | 5 | 987.00 |

## Project structure

```text
.
├── schema.sql           # Tables, constraints, and sample data
├── queries.sql          # Ten labeled example queries
├── run_queries.py       # Builds the database and prints query results
├── test_project.py      # Standard-library tests
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9 or newer
- No third-party Python packages
- SQLite 3 (included with Python on most systems)

## Run the project

From the repository directory:

```bash
python run_queries.py
```

The script:

1. Deletes a previously generated `bookshop.db`.
2. Loads `schema.sql`.
3. Runs every query in `queries.sql`.
4. Prints a formatted table for each result.

The generated database is intentionally untracked and should not be committed.
You can inspect it with the SQLite CLI:

```bash
sqlite3 bookshop.db
```

To rerun just the schema:

```bash
sqlite3 bookshop.db < schema.sql
```

To run just the queries:

```bash
sqlite3 bookshop.db < queries.sql
```

## Run the tests

```bash
python -m unittest -v
```

The tests verify database construction, foreign keys, constraints, and the
query labels used by `run_queries.py`.

## Notes on SQL and SQLite

- `FOREIGN KEY` enforcement is enabled with `PRAGMA foreign_keys = ON`.
- Date columns use ISO text format (`YYYY-MM-DD`) so they sort chronologically.
- `CHECK` constraints prevent negative stock, non-positive prices, and invalid quantities.
- Example prices use `REAL`; a production accounting system should use integer
  cents or a fixed-precision decimal value to avoid floating-point rounding issues.

## Possible extensions

- Add a `reviews` table with ratings and customer comments
- Track discounts and payments
- Add inventory update transactions
- Recreate the database in PostgreSQL
- Export the query results to Power BI or Tableau
