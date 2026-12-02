# Volleyball Competition Database (SQL)

[Open the notebook in Google Colab](https://colab.research.google.com/github/240183011-boop/portfolio/blob/main/project3-volleyball-database/notebook.ipynb)

**Team project** with Dana Belgibek and Diana Akhmetova.

**My role:** I wrote `create_tables.sql`: the 12 tables with their primary keys, foreign keys, `UNIQUE`
and `CHECK` constraints. These constraints later caught a real error in the sample data (two teams
with the same coach). I also wrote the SQL queries in `queries.sql` (joins, aggregation, subqueries and
correlated subqueries). My teammates made the entity-relationship (ER) diagram, the normalization
documentation and the sample data.

## Question
How can a volleyball federation store tournaments, teams, players, matches, set scores and
sponsors in one database so that the data stays correct and has no repeated information,
and how can SQL answer typical questions about it?

## Data
- Sample data in 12 tables with 57 variables (columns) in total, 2 to 7 per table, and 1,120 rows
  (100 rows in each table except Position, which has 20).
- One row is one object of its table: one tournament, one player, one match, one set, and so on.
  For example, one row of SetResult is the score of one set of one match.
- The data uses real tournament, team and player names, but many values (for example match results
  and sponsorship amounts) were made up for practice, so the numbers are not official statistics.
- All data is in `insert_data.sql`.

## Method
- **Design:** an entity-relationship (ER) diagram with 12 tables, normalized to third normal form
  (3NF) so that each fact is stored only once (full check in `normalization_3NF.pdf`).
- **Constraints:** primary keys, foreign keys, `UNIQUE` and `CHECK` rules in `create_tables.sql`.
- **Queries:** 30 SQL queries in `queries.sql`: joins, aggregation (`GROUP BY`), subqueries and
  correlated subqueries.
- **Notebook:** builds the database in SQLite (built into Python), tests the constraints with wrong
  rows, runs all queries, draws charts from query results and runs data quality checks.

## Main result
The 12-table design stores each fact once, and its constraints rejected every wrong row in the tests
(a coach for two teams, a 6th set, a player in a team that does not exist, a negative capacity); they
also found two real errors in our original insert script, which are now fixed. All 30 queries run
correctly. The data quality checks show that the sample data is incomplete (only 25 of 100 matches
have set scores) and that storing sets won twice allowed 2 of those 25 matches to contradict themselves.

![ER diagram of the volleyball database](er_diagram.png)

*The 12 tables (rectangles), their columns (ovals; purple = primary key, green = foreign key)
and the relationships between them (diamonds; 1 / N / M = one or many).*

## What I learned
Constraints are the database's first line of defence: they turned silent data errors into clear
error messages. But they cannot catch everything, so it is worth writing SQL checks for consistency
and avoiding storing values that can be calculated from other tables.

## How to run
- **Notebook:** open it in Google Colab (link above) and choose **Runtime → Run all**.
  It needs only Python with pandas, matplotlib and seaborn; SQLite is built into Python.
- **SQL only:** run `create_tables.sql`, then `insert_data.sql`, then any query from `queries.sql`
  in a SQL database (tested with SQLite).

## Files
- `notebook.ipynb`: builds the database and runs everything, from top to bottom
- `create_tables.sql`: tables and constraints
- `insert_data.sql`: sample data (the two fixes are described at the top of the file)
- `queries.sql`: 30 SQL queries
- `er_diagram.png`: ER diagram
- `normalization_3NF.pdf`: normalization documentation
