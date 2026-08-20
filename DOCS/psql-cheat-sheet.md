# PostgreSQL `psql` Cheat Sheet

`psql` is the command-line client for PostgreSQL.

It allows you to:

* connect to a PostgreSQL server;
* execute SQL queries;
* inspect databases, tables, schemas, and extensions;
* manage database objects;
* run special `psql` commands.

---

## 1. Connect to PostgreSQL

### PostgreSQL running locally

```bash
psql -U username -d database_name
```

Example:

```bash
psql -U rag_user -d rag_course
```

### PostgreSQL running in Docker Compose

```bash
docker compose exec postgres psql -U rag_user -d rag_course
```

Here:

```text
postgres
```

is the Docker Compose service name.

After connecting, you will see a prompt similar to:

```text
rag_course=#
```

This means that you are connected to the `rag_course` database.

---

# 2. SQL Commands vs `psql` Commands

Inside `psql`, you can use two different types of commands.

## SQL Commands

Regular SQL commands are executed by the PostgreSQL server.

Examples:

```sql
SELECT * FROM users;
```

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL
);
```

```sql
INSERT INTO users(name)
VALUES ('John');
```

SQL commands normally end with:

```text
;
```

---

## `psql` Meta-Commands

`psql` also has its own commands.

They start with:

```text
\
```

Examples:

```text
\l
\dt
\d users
\q
```

These commands are executed by the `psql` client, not by the PostgreSQL server.

They do **not** require a semicolon.

---

# 3. Show Databases

```text
\l
```

or:

```text
\list
```

SQL alternative:

```sql
SELECT datname
FROM pg_database;
```

Do not use:

```sql
SHOW DATABASES;
```

That syntax is commonly used with MySQL, not PostgreSQL.

---

# 4. Show the Current Database

```sql
SELECT current_database();
```

You can also check connection information with:

```text
\conninfo
```

---

# 5. Connect to Another Database

```text
\c database_name
```

Example:

```text
\c rag_course
```

Long form:

```text
\connect rag_course
```

---

# 6. Show Tables

Show tables in the current database:

```text
\dt
```

Typical output:

```text
 Schema |   Name    | Type  |  Owner
--------+-----------+-------+----------
 public | documents | table | rag_user
```

---

# 7. Show Table Structure

```text
\d table_name
```

Example:

```text
\d documents
```

This shows:

* columns;
* data types;
* default values;
* indexes;
* primary keys;
* constraints.

For more details:

```text
\d+ documents
```

---

# 8. Show Schemas

```text
\dn
```

PostgreSQL objects belong to schemas.

For example:

```text
public.documents
```

means:

```text
schema = public
table  = documents
```

---

# 9. Show Sequences

```text
\ds
```

For example, a table created with:

```sql
id BIGSERIAL PRIMARY KEY
```

may automatically create a sequence such as:

```text
documents_id_seq
```

---

# 10. Show Installed Extensions

```text
\dx
```

For example, after:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

you should see:

```text
vector
```

in the list of extensions.

---

# 11. Show PostgreSQL Users and Roles

```text
\du
```

This displays PostgreSQL roles and their privileges.

---

# 12. View Table Data

Use normal SQL:

```sql
SELECT *
FROM users;
```

For large tables, select only the columns you need:

```sql
SELECT id, name
FROM users;
```

For a table containing large vector values, avoid:

```sql
SELECT *
FROM documents;
```

because an embedding may contain hundreds of numbers.

Instead:

```sql
SELECT
    id,
    title,
    content
FROM documents;
```

or:

```sql
SELECT
    id,
    title,
    LEFT(content, 60)
FROM documents;
```

---

# 13. pgvector Useful Queries

Show vector dimensions:

```sql
SELECT
    title,
    vector_dims(embedding)
FROM documents;
```

For a `VECTOR(768)` column, the result should be:

```text
768
```

---

## Cosine Distance

With pgvector:

```sql
embedding <=> query_vector
```

calculates cosine distance.

Example:

```sql
SELECT
    title,
    embedding <=> '[...]' AS distance
FROM documents
ORDER BY embedding <=> '[...]'
LIMIT 3;
```

Remember:

```text
smaller distance = more similar
```

---

# 14. Pager and `(END)`

If a query produces a large amount of output, `psql` may open it in a pager such as `less`.

You may see:

```text
(END)
```

at the bottom of the screen.

To exit the pager, normally press:

```text
q
```

Make sure the keyboard is using an English layout.

---

## Disable the Pager

To disable the pager for the current `psql` session:

```text
\pset pager off
```

After that, query results will be printed directly in the terminal.

To enable it again:

```text
\pset pager on
```

For classroom work, disabling it is often convenient:

```text
\pset pager off
```

---

# 15. Cancel an SQL Command

If a query is running for too long, press:

```text
Ctrl+C
```

This cancels the current PostgreSQL query.

It does **not** normally exit `psql`.

---

# 16. Multi-Line SQL Commands

SQL statements may span multiple lines.

For example:

```sql
SELECT
    id,
    title,
    content
FROM documents
WHERE id > 5;
```

`psql` waits until it sees:

```text
;
```

before executing the statement.

---

# 17. If You Forgot the Semicolon

For example:

```text
rag_course=# SELECT *
rag_course-# FROM documents
rag_course-#
```

The prompt changes from:

```text
=#
```

to something similar to:

```text
-#
```

This means that `psql` is waiting for the rest of the SQL statement.

Finish it with:

```text
;
```

Example:

```text
rag_course-# ;
```

---

# 18. Clear an Unfinished SQL Command

If you started writing a query but do not want to execute it:

```text
\r
```

This clears the current query buffer.

Example:

```text
rag_course=# SELECT *
rag_course-# FROM some_wrong_table
rag_course-# \r
Query buffer reset (cleared).
```

---

# 19. Show the Current Query Buffer

```text
\p
```

Useful when writing a long multi-line query.

---

# 20. Execute the Current Query Buffer

Usually SQL is executed with:

```text
;
```

You can also use:

```text
\g
```

For example:

```text
SELECT current_database()
\g
```

---

# 21. Command History

Use:

```text
↑
```

and:

```text
↓
```

to move through previously executed commands.

This is useful for modifying and repeating SQL queries.

---

# 22. Clear the Terminal

From inside `psql`, you can execute a shell command with:

```text
\!
```

For example:

```text
\! clear
```

On Linux/macOS this clears the terminal.

---

# 23. Execute a Shell Command

You can run operating-system commands without leaving `psql`.

Example:

```text
\! pwd
```

or:

```text
\! ls
```

---

# 24. Show Help

Show help for `psql` commands:

```text
\?
```

Show SQL command help:

```text
\h
```

For a specific SQL command:

```text
\h CREATE TABLE
```

or:

```text
\h SELECT
```

---

# 25. Exit `psql`

Use:

```text
\q
```

You will return to the normal terminal shell.

For example:

```text
rag_course=# \q
(.venv) user@computer:~/project$
```

---

# 26. Most Useful Commands

| Command           | Description                     |
| ----------------- | -------------------------------- |
| `\l`              | List databases                  |
| `\c database`     | Connect to a database           |
| `\conninfo`       | Show current connection         |
| `\dt`             | List tables                     |
| `\d table`        | Show table structure            |
| `\d+ table`       | Show detailed table information |
| `\dn`             | List schemas                    |
| `\ds`             | List sequences                  |
| `\dx`             | List extensions                 |
| `\du`             | List users/roles                |
| `\pset pager off` | Disable pager                   |
| `\p`              | Show current query buffer       |
| `\r`              | Clear current query buffer      |
| `\?`              | Show `psql` help                |
| `\h`              | Show SQL help                   |
| `\q`              | Exit `psql`                     |

---

# 27. Typical RAG Course Workflow

Connect:

```bash
docker compose exec postgres psql -U rag_user -d rag_course
```

Disable pager:

```text
\pset pager off
```

Check databases:

```text
\l
```

Check current connection:

```text
\conninfo
```

Check extensions:

```text
\dx
```

Check tables:

```text
\dt
```

Inspect the `documents` table:

```text
\d documents
```

View document data without printing embeddings:

```sql
SELECT
    id,
    title,
    LEFT(content, 60)
FROM documents;
```

Check vector dimensions:

```sql
SELECT
    title,
    vector_dims(embedding)
FROM documents;
```

Exit:

```text
\q
```

---

# 28. Remember

```text
SQL command
    ↓
PostgreSQL Server
```

Examples:

```sql
SELECT ...
INSERT ...
UPDATE ...
CREATE TABLE ...
```

while:

```text
psql meta-command
    ↓
psql client
```

Examples:

```text
\l
\dt
\d
\dx
\q
```

The easiest rule to remember is:

```text
SQL usually ends with ;

psql commands start with \
```
