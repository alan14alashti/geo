# Lesson 1: PostgreSQL Basics

Welcome to your first lesson! In this lesson, you'll learn the fundamentals of PostgreSQL and basic SQL operations.

## 📖 What You'll Learn

1. Setting up PostgreSQL with Docker
2. Connecting to the database
3. Creating tables and defining schemas
4. CRUD operations (Create, Read, Update, Delete)
5. Data types and constraints
6. Basic queries and filtering

## 🎯 Learning Objectives

By the end of this lesson, you will be able to:
- ✅ Connect to a PostgreSQL database
- ✅ Create and modify tables
- ✅ Insert, query, update, and delete data
- ✅ Use WHERE clauses to filter data
- ✅ Understand PostgreSQL data types

---

## Part 1: Database Setup

### Starting the Database

First, start your PostgreSQL database using Docker Compose:

```bash
docker-compose up -d
```

Verify it's running:

```bash
docker-compose ps
```

You should see the `geo-postgres` container running.

### Connection Information

- **Host**: localhost
- **Port**: 5432
- **Database**: geodb
- **Username**: geouser
- **Password**: geopass

---

## Part 2: PostgreSQL Data Types

PostgreSQL has many data types. Here are the most common ones:

### Numeric Types
- `INTEGER` / `INT`: Whole numbers (-2,147,483,648 to 2,147,483,647)
- `BIGINT`: Large whole numbers
- `DECIMAL(precision, scale)`: Exact decimal numbers
- `NUMERIC(precision, scale)`: Same as DECIMAL
- `REAL`: Floating-point (6 decimal digits precision)
- `DOUBLE PRECISION`: Floating-point (15 decimal digits precision)

### String Types
- `VARCHAR(n)`: Variable-length string with limit
- `CHAR(n)`: Fixed-length string
- `TEXT`: Variable unlimited length string

### Date/Time Types
- `DATE`: Date only (YYYY-MM-DD)
- `TIME`: Time only (HH:MM:SS)
- `TIMESTAMP`: Date and time
- `TIMESTAMPTZ`: Timestamp with timezone

### Boolean
- `BOOLEAN`: TRUE or FALSE

### Other Common Types
- `UUID`: Universally unique identifier
- `JSON` / `JSONB`: JSON data (JSONB is better for querying)
- `ARRAY`: Array of any type

---

## Part 3: Creating Your First Table

Let's create a simple `users` table:

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    full_name VARCHAR(100),
    age INTEGER,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Understanding the Schema

- `id SERIAL PRIMARY KEY`: Auto-incrementing ID, unique identifier
- `NOT NULL`: Field cannot be empty
- `UNIQUE`: No two rows can have the same value
- `DEFAULT`: Default value if none provided

---

## Part 4: CRUD Operations

### Create (INSERT)

```sql
-- Insert a single user
INSERT INTO users (username, email, full_name, age)
VALUES ('john_doe', 'john@example.com', 'John Doe', 30);

-- Insert multiple users
INSERT INTO users (username, email, full_name, age) VALUES
    ('jane_smith', 'jane@example.com', 'Jane Smith', 28),
    ('bob_wilson', 'bob@example.com', 'Bob Wilson', 35),
    ('alice_brown', 'alice@example.com', 'Alice Brown', 25);

-- Insert and return the created row
INSERT INTO users (username, email, full_name, age)
VALUES ('charlie_davis', 'charlie@example.com', 'Charlie Davis', 32)
RETURNING *;
```

### Read (SELECT)

```sql
-- Select all columns from all rows
SELECT * FROM users;

-- Select specific columns
SELECT username, email, age FROM users;

-- Select with WHERE clause
SELECT * FROM users WHERE age > 30;

-- Select with multiple conditions
SELECT * FROM users WHERE age > 25 AND is_active = TRUE;

-- Select with OR
SELECT * FROM users WHERE age < 26 OR age > 32;

-- Select with LIKE (pattern matching)
SELECT * FROM users WHERE username LIKE 'j%';  -- Starts with 'j'
SELECT * FROM users WHERE email LIKE '%@example.com';  -- Ends with domain

-- Select with IN
SELECT * FROM users WHERE username IN ('john_doe', 'jane_smith');

-- Select with ORDER BY
SELECT * FROM users ORDER BY age DESC;  -- Descending
SELECT * FROM users ORDER BY created_at ASC;  -- Ascending (default)

-- Select with LIMIT
SELECT * FROM users LIMIT 3;

-- Select with OFFSET (skip first N rows)
SELECT * FROM users OFFSET 2 LIMIT 3;
```

### Update (UPDATE)

```sql
-- Update a single field
UPDATE users
SET age = 31
WHERE username = 'john_doe';

-- Update multiple fields
UPDATE users
SET full_name = 'Jane M. Smith', age = 29
WHERE username = 'jane_smith';

-- Update with condition
UPDATE users
SET is_active = FALSE
WHERE age > 33;

-- Update and return modified rows
UPDATE users
SET age = age + 1  -- Increment age by 1
WHERE username = 'bob_wilson'
RETURNING *;
```

### Delete (DELETE)

```sql
-- Delete specific row
DELETE FROM users WHERE username = 'charlie_davis';

-- Delete with condition
DELETE FROM users WHERE is_active = FALSE;

-- Delete and return deleted rows
DELETE FROM users WHERE age < 26 RETURNING *;

-- Delete all rows (be careful!)
-- DELETE FROM users;  -- Uncomment to use (dangerous!)
```

---

## Part 5: More Advanced Concepts

### Constraints

```sql
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10, 2) CHECK (price > 0),
    quantity INTEGER DEFAULT 0 CHECK (quantity >= 0),
    category VARCHAR(50),
    sku VARCHAR(50) UNIQUE NOT NULL
);
```

### Altering Tables

```sql
-- Add a column
ALTER TABLE users ADD COLUMN phone VARCHAR(20);

-- Drop a column
ALTER TABLE users DROP COLUMN phone;

-- Rename a column
ALTER TABLE users RENAME COLUMN full_name TO name;

-- Change column type
ALTER TABLE users ALTER COLUMN age TYPE SMALLINT;
/
-- Add constraint
ALTER TABLE users ADD CONSTRAINT check_age CHECK (age >= 18);
```

### Indexes for Performance

```sql
-- Create index on frequently queried column
CREATE INDEX idx_users_email ON users(email);

-- Create index on multiple columns
CREATE INDEX idx_users_active_age ON users(is_active, age);

-- Drop index
DROP INDEX idx_users_email;
```

---

## 🎯 Hands-On Exercises

### Exercise 1: Create a Books Table

Create a `books` table with the following requirements:
- Auto-incrementing ID
- Title (required, max 200 characters)
- Author (required, max 100 characters)
- ISBN (required, unique, max 20 characters)
- Publication year (integer)
- Price (decimal with 2 decimal places)
- In stock (boolean, default TRUE)
- Created timestamp

<details>
<summary>💡 Solution</summary>

```sql
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(100) NOT NULL,
    isbn VARCHAR(20) NOT NULL UNIQUE,
    publication_year INTEGER,
    price DECIMAL(10, 2),
    in_stock BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```
</details>

### Exercise 2: Insert Sample Data

Insert at least 5 books into your `books` table.

<details>
<summary>💡 Solution</summary>

```sql
INSERT INTO books (title, author, isbn, publication_year, price) VALUES
    ('The Great Gatsby', 'F. Scott Fitzgerald', '978-0743273565', 1925, 14.99),
    ('To Kill a Mockingbird', 'Harper Lee', '978-0061120084', 1960, 18.99),
    ('1984', 'George Orwell', '978-0451524935', 1949, 15.99),
    ('Pride and Prejudice', 'Jane Austen', '978-0141439518', 1813, 12.99),
    ('The Catcher in the Rye', 'J.D. Salinger', '978-0316769488', 1951, 16.99);
```
</details>

### Exercise 3: Query Practice

Write queries to:
1. Find all books published after 1950
2. Find books priced between $10 and $16
3. Find books by authors whose name starts with 'J'
4. Count how many books are in stock
5. Find the most expensive book

<details>
<summary>💡 Solutions</summary>

```sql
-- 1. Books published after 1950
SELECT * FROM books WHERE publication_year > 1950;

-- 2. Books priced between $10 and $16
SELECT * FROM books WHERE price BETWEEN 10 AND 16;

-- 3. Books by authors starting with 'J'
SELECT * FROM books WHERE author LIKE 'J%';

-- 4. Count books in stock
SELECT COUNT(*) FROM books WHERE in_stock = TRUE;

-- 5. Most expensive book
SELECT * FROM books ORDER BY price DESC LIMIT 1;
```
</details>

### Exercise 4: Update and Delete

1. Increase all book prices by 10%
2. Mark books published before 1900 as out of stock
3. Delete books that are out of stock and priced under $10

<details>
<summary>💡 Solutions</summary>

```sql
-- 1. Increase all prices by 10%
UPDATE books SET price = price * 1.10;

-- 2. Mark old books as out of stock
UPDATE books SET in_stock = FALSE WHERE publication_year < 1900;

-- 3. Delete cheap out-of-stock books
DELETE FROM books WHERE in_stock = FALSE AND price < 10;
```
</details>

---

## 💻 Code Examples

Now let's see how to do all of this in **Python** and **Go**!

### Python Example

See the complete working example: `python-examples/lesson1/basic_crud.py`

Key concepts:
- Using `psycopg2` library
- Connection management
- Executing queries
- Handling results

### Go Example

See the complete working example: `go-examples/lesson1/basic_crud.go`

Key concepts:
- Using `pgx` library
- Connection pooling
- Scanning results
- Error handling

---

## 📚 Key Takeaways

1. **PostgreSQL** is a powerful relational database
2. **CRUD** operations are the foundation of database interaction
3. **Data types** and **constraints** ensure data integrity
4. **Indexes** improve query performance
5. **Always use WHERE** clauses carefully to avoid unintended modifications

---

## 🎓 Next Steps

Congratulations! You've completed Lesson 1! 🎉

You now understand:
- ✅ Basic SQL operations
- ✅ Table creation and modification
- ✅ Data types and constraints
- ✅ Querying and filtering data

**Ready for more?** Move on to [Lesson 2: Intermediate PostgreSQL](../02-intermediate-postgresql/README.md) to learn about:
- Table relationships and JOINs
- Aggregations and GROUP BY
- Subqueries and CTEs
- Advanced indexing strategies

---

## 🔍 Additional Resources

- [PostgreSQL Tutorial](https://www.postgresql.org/docs/current/tutorial.html)
- [SQL Style Guide](https://www.sqlstyle.guide/)
- [PostgreSQL Data Types](https://www.postgresql.org/docs/current/datatype.html)

## 💡 Pro Tips

1. Always use transactions for multiple related operations
2. Use `RETURNING *` to see what was inserted/updated/deleted
3. Create indexes on columns you frequently query
4. Use `EXPLAIN ANALYZE` to understand query performance
5. Regular backups are essential (use `pg_dump`)

---

Happy learning! 🚀
