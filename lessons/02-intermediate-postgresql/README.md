# Lesson 2: Intermediate PostgreSQL

Welcome to Lesson 2! Now that you understand the basics, let's explore more advanced PostgreSQL features.

## 📖 What You'll Learn

1. Table relationships (Foreign Keys)
2. JOIN operations (INNER, LEFT, RIGHT, FULL)
3. Aggregate functions and GROUP BY
4. Subqueries and Common Table Expressions (CTEs)
5. Transactions and ACID properties
6. Indexes and query optimization

## 🎯 Learning Objectives

By the end of this lesson, you will be able to:
- ✅ Design relational database schemas
- ✅ Use JOINs to combine data from multiple tables
- ✅ Perform complex aggregations
- ✅ Write efficient queries with CTEs
- ✅ Use transactions for data integrity
- ✅ Optimize queries with indexes

---

## Part 1: Table Relationships and Foreign Keys

### Understanding Relationships

In relational databases, tables can have three types of relationships:

1. **One-to-Many**: One record in Table A relates to many records in Table B
2. **Many-to-Many**: Multiple records in Table A relate to multiple records in Table B
3. **One-to-One**: One record in Table A relates to one record in Table B

### Creating Related Tables

Let's build a simple e-commerce schema:

```sql
-- Categories table (parent)
CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Products table (child) - references categories
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL CHECK (price >= 0),
    category_id INTEGER NOT NULL,
    stock INTEGER DEFAULT 0 CHECK (stock >= 0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
);

-- Orders table
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    customer_email VARCHAR(100) NOT NULL,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total_amount DECIMAL(10, 2) DEFAULT 0,
    status VARCHAR(20) DEFAULT 'pending'
);

-- Order items table (junction table for many-to-many)
CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE RESTRICT
);
```

### Understanding Foreign Key Options

- `ON DELETE CASCADE`: When parent is deleted, delete all children
- `ON DELETE RESTRICT`: Prevent deletion if children exist
- `ON DELETE SET NULL`: Set foreign key to NULL when parent is deleted
- `ON DELETE SET DEFAULT`: Set foreign key to default value

### Inserting Sample Data

```sql
-- Insert categories
INSERT INTO categories (name, description) VALUES
    ('Electronics', 'Electronic devices and accessories'),
    ('Books', 'Physical and digital books'),
    ('Clothing', 'Apparel and fashion items'),
    ('Home & Garden', 'Home improvement and gardening');

-- Insert products
INSERT INTO products (name, description, price, category_id, stock) VALUES
    ('Laptop', 'High-performance laptop', 999.99, 1, 50),
    ('Smartphone', 'Latest model smartphone', 699.99, 1, 100),
    ('USB Cable', 'USB-C cable 2m', 12.99, 1, 500),
    ('Python Programming', 'Learn Python the hard way', 29.99, 2, 200),
    ('PostgreSQL Book', 'Mastering PostgreSQL', 39.99, 2, 150),
    ('T-Shirt', 'Cotton t-shirt', 19.99, 3, 300),
    ('Garden Hose', '50ft garden hose', 24.99, 4, 75);
```

---

## Part 2: JOIN Operations

JOINs combine rows from two or more tables based on a related column.

### INNER JOIN

Returns only rows that have matching values in both tables.

```sql
-- Get products with their category names
SELECT 
    p.name AS product_name,
    p.price,
    c.name AS category_name
FROM products p
INNER JOIN categories c ON p.category_id = c.id;
```

### LEFT JOIN (LEFT OUTER JOIN)

Returns all rows from the left table, and matching rows from the right table. NULL for non-matching rows.

```sql
-- Get all categories and their product count (including categories with no products)
SELECT 
    c.name AS category_name,
    COUNT(p.id) AS product_count
FROM categories c
LEFT JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name
ORDER BY product_count DESC;
```

### RIGHT JOIN (RIGHT OUTER JOIN)

Returns all rows from the right table, and matching rows from the left table.

```sql
-- Similar to LEFT JOIN but with tables reversed
SELECT 
    c.name AS category_name,
    p.name AS product_name
FROM products p
RIGHT JOIN categories c ON p.category_id = c.id;
```

### FULL OUTER JOIN

Returns all rows when there's a match in either table.

```sql
-- Get all categories and products (rare to use)
SELECT 
    c.name AS category_name,
    p.name AS product_name
FROM categories c
FULL OUTER JOIN products p ON c.id = p.category_id;
```

### Multiple JOINs

```sql
-- Get order details with product and category information
SELECT 
    o.id AS order_id,
    o.customer_name,
    p.name AS product_name,
    c.name AS category_name,
    oi.quantity,
    oi.unit_price,
    (oi.quantity * oi.unit_price) AS line_total
FROM orders o
INNER JOIN order_items oi ON o.id = oi.order_id
INNER JOIN products p ON oi.product_id = p.id
INNER JOIN categories c ON p.category_id = c.id
ORDER BY o.id, oi.id;
```

---

## Part 3: Aggregate Functions and GROUP BY

### Common Aggregate Functions

- `COUNT()`: Count rows
- `SUM()`: Sum values
- `AVG()`: Average value
- `MIN()`: Minimum value
- `MAX()`: Maximum value
- `STRING_AGG()`: Concatenate strings

### GROUP BY Basics

```sql
-- Count products per category
SELECT 
    category_id,
    COUNT(*) AS product_count,
    AVG(price) AS avg_price,
    MIN(price) AS min_price,
    MAX(price) AS max_price
FROM products
GROUP BY category_id;
```

### GROUP BY with JOIN

```sql
-- Same as above but with category names
SELECT 
    c.name AS category_name,
    COUNT(p.id) AS product_count,
    AVG(p.price)::NUMERIC(10,2) AS avg_price,
    SUM(p.stock) AS total_stock
FROM categories c
LEFT JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name
ORDER BY product_count DESC;
```

### HAVING Clause

Filter groups (like WHERE but for aggregates).

```sql
-- Get categories with more than 2 products
SELECT 
    c.name AS category_name,
    COUNT(p.id) AS product_count
FROM categories c
INNER JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name
HAVING COUNT(p.id) > 2
ORDER BY product_count DESC;
```

### Advanced Aggregation

```sql
-- Product statistics by category
SELECT 
    c.name AS category,
    COUNT(p.id) AS total_products,
    SUM(p.stock) AS total_stock,
    SUM(p.stock * p.price)::NUMERIC(10,2) AS inventory_value,
    STRING_AGG(p.name, ', ' ORDER BY p.price DESC) AS products
FROM categories c
LEFT JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name;
```

---

## Part 4: Subqueries

### Subquery in WHERE Clause

```sql
-- Find products more expensive than average
SELECT name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products)
ORDER BY price DESC;
```

### Subquery with IN

```sql
-- Find products in categories with more than 2 products
SELECT name, price
FROM products
WHERE category_id IN (
    SELECT category_id
    FROM products
    GROUP BY category_id
    HAVING COUNT(*) > 2
);
```

### Subquery in SELECT (Scalar Subquery)

```sql
-- Show each product with category average price
SELECT 
    name,
    price,
    (SELECT AVG(price) 
     FROM products p2 
     WHERE p2.category_id = p1.category_id) AS category_avg_price
FROM products p1;
```

### Correlated Subquery

```sql
-- Find products that are the most expensive in their category
SELECT p1.name, p1.price, c.name AS category
FROM products p1
INNER JOIN categories c ON p1.category_id = c.id
WHERE p1.price = (
    SELECT MAX(p2.price)
    FROM products p2
    WHERE p2.category_id = p1.category_id
);
```

---

## Part 5: Common Table Expressions (CTEs)

CTEs make complex queries more readable and maintainable.

### Basic CTE

```sql
-- Same query as above but with CTE
WITH category_stats AS (
    SELECT 
        category_id,
        AVG(price) AS avg_price,
        COUNT(*) AS product_count
    FROM products
    GROUP BY category_id
)
SELECT 
    p.name,
    p.price,
    cs.avg_price,
    cs.product_count
FROM products p
INNER JOIN category_stats cs ON p.category_id = cs.category_id
WHERE p.price > cs.avg_price;
```

### Multiple CTEs

```sql
-- Complex analysis with multiple CTEs
WITH 
expensive_products AS (
    SELECT * FROM products WHERE price > 100
),
category_totals AS (
    SELECT 
        category_id,
        COUNT(*) AS total_count,
        SUM(stock) AS total_stock
    FROM products
    GROUP BY category_id
)
SELECT 
    c.name AS category,
    COUNT(ep.id) AS expensive_count,
    ct.total_count,
    ct.total_stock
FROM categories c
LEFT JOIN expensive_products ep ON c.id = ep.category_id
INNER JOIN category_totals ct ON c.id = ct.category_id
GROUP BY c.id, c.name, ct.total_count, ct.total_stock;
```

### Recursive CTE (Advanced)

Useful for hierarchical data like organization charts or category trees.

```sql
-- Create a hierarchical categories table
CREATE TABLE categories_hierarchy (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    parent_id INTEGER REFERENCES categories_hierarchy(id)
);

-- Recursive query to get all descendants
WITH RECURSIVE category_tree AS (
    -- Base case: top-level categories
    SELECT id, name, parent_id, 1 AS level
    FROM categories_hierarchy
    WHERE parent_id IS NULL
    
    UNION ALL
    
    -- Recursive case: children
    SELECT ch.id, ch.name, ch.parent_id, ct.level + 1
    FROM categories_hierarchy ch
    INNER JOIN category_tree ct ON ch.parent_id = ct.id
)
SELECT * FROM category_tree ORDER BY level, id;
```

---

## Part 6: Transactions

Transactions ensure data integrity with ACID properties.

### Basic Transaction

```sql
BEGIN;

INSERT INTO orders (customer_name, customer_email, total_amount)
VALUES ('John Doe', 'john@example.com', 0)
RETURNING id;  -- Let's say this returns order_id = 1

INSERT INTO order_items (order_id, product_id, quantity, unit_price)
VALUES 
    (1, 1, 2, 999.99),
    (1, 3, 3, 12.99);

UPDATE orders 
SET total_amount = (
    SELECT SUM(quantity * unit_price) 
    FROM order_items 
    WHERE order_id = 1
)
WHERE id = 1;

COMMIT;  -- Or ROLLBACK to undo everything
```

### Transaction with Error Handling

```sql
BEGIN;

-- Deduct from stock
UPDATE products 
SET stock = stock - 2 
WHERE id = 1 AND stock >= 2;

-- Check if update was successful
DO $$
BEGIN
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Insufficient stock';
    END IF;
END $$;

COMMIT;
```

---

## Part 7: Indexes and Performance

### Creating Indexes

```sql
-- Index on single column
CREATE INDEX idx_products_price ON products(price);

-- Index on multiple columns
CREATE INDEX idx_products_category_price ON products(category_id, price);

-- Unique index
CREATE UNIQUE INDEX idx_products_name ON products(name);

-- Partial index (index only rows meeting condition)
CREATE INDEX idx_products_expensive ON products(price) 
WHERE price > 100;
```

### Analyzing Query Performance

```sql
-- See query execution plan
EXPLAIN SELECT * FROM products WHERE price > 100;

-- See actual execution with timing
EXPLAIN ANALYZE SELECT * FROM products WHERE price > 100;
```

### Query Optimization Tips

1. Use indexes on frequently queried columns
2. Avoid `SELECT *`; specify only needed columns
3. Use LIMIT when you don't need all rows
4. Use EXISTS instead of COUNT when checking existence
5. Index foreign keys

---

## 🎯 Hands-On Exercises

### Exercise 1: Create Schema

Create the complete e-commerce schema shown above and insert sample data.

### Exercise 2: JOIN Practice

Write queries to:
1. List all products with their category names
2. Show categories with no products
3. Get total inventory value per category
4. Find the most expensive product in each category

<details>
<summary>💡 Solutions</summary>

```sql
-- 1. Products with categories
SELECT p.name, p.price, c.name AS category
FROM products p
INNER JOIN categories c ON p.category_id = c.id;

-- 2. Categories with no products
SELECT c.name
FROM categories c
LEFT JOIN products p ON c.id = p.category_id
WHERE p.id IS NULL;

-- 3. Inventory value per category
SELECT 
    c.name,
    SUM(p.stock * p.price)::NUMERIC(10,2) AS inventory_value
FROM categories c
INNER JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name;

-- 4. Most expensive product per category
WITH ranked_products AS (
    SELECT 
        p.*,
        c.name AS category_name,
        ROW_NUMBER() OVER (PARTITION BY p.category_id ORDER BY p.price DESC) AS rn
    FROM products p
    INNER JOIN categories c ON p.category_id = c.id
)
SELECT name, price, category_name
FROM ranked_products
WHERE rn = 1;
```
</details>

### Exercise 3: Aggregation Challenge

Write a query that shows:
- Category name
- Number of products
- Average price
- Total stock value
- List of all product names (comma-separated)

Only include categories with average price > $20.

<details>
<summary>💡 Solution</summary>

```sql
SELECT 
    c.name AS category,
    COUNT(p.id) AS product_count,
    AVG(p.price)::NUMERIC(10,2) AS avg_price,
    SUM(p.stock * p.price)::NUMERIC(10,2) AS stock_value,
    STRING_AGG(p.name, ', ' ORDER BY p.name) AS products
FROM categories c
INNER JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name
HAVING AVG(p.price) > 20
ORDER BY avg_price DESC;
```
</details>

### Exercise 4: CTE Practice

Use a CTE to find products that are:
1. Above average price for their category
2. In stock
3. From categories with more than 1 product

<details>
<summary>💡 Solution</summary>

```sql
WITH category_stats AS (
    SELECT 
        category_id,
        AVG(price) AS avg_price,
        COUNT(*) AS product_count
    FROM products
    GROUP BY category_id
    HAVING COUNT(*) > 1
)
SELECT 
    p.name,
    p.price,
    p.stock,
    c.name AS category,
    cs.avg_price::NUMERIC(10,2) AS category_avg
FROM products p
INNER JOIN categories c ON p.category_id = c.id
INNER JOIN category_stats cs ON p.category_id = cs.category_id
WHERE p.price > cs.avg_price AND p.stock > 0
ORDER BY p.price DESC;
```
</details>

---

## 💻 Code Examples

Check out the Python and Go examples:
- `python-examples/lesson2/` - Python implementations
- `go-examples/lesson2/` - Go implementations

---

## 📚 Key Takeaways

1. **Foreign keys** maintain referential integrity
2. **JOINs** combine data from multiple tables
3. **GROUP BY** aggregates data into groups
4. **Subqueries** solve complex problems step by step
5. **CTEs** make complex queries readable
6. **Transactions** ensure data integrity
7. **Indexes** speed up queries

---

## 🎓 Next Steps

Congratulations! You've completed Lesson 2! 🎉

Ready for spatial data? Move on to [Lesson 3: PostGIS Introduction](../03-postgis-intro/README.md) to learn about:
- Geographic data types
- Spatial queries
- Distance calculations
- Real-world mapping applications

---

## 🔍 Additional Resources

- [PostgreSQL JOIN Documentation](https://www.postgresql.org/docs/current/tutorial-join.html)
- [Window Functions](https://www.postgresql.org/docs/current/tutorial-window.html)
- [Query Performance Tips](https://www.postgresql.org/docs/current/performance-tips.html)

Happy learning! 🚀

