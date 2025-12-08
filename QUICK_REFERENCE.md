# PostgreSQL & PostGIS Quick Reference

A cheat sheet for common operations.

## 🔌 Connection

### Python
```python
import psycopg2
conn = psycopg2.connect(
    host="localhost", port=5432,
    database="geodb", user="geouser", password="geopass"
)
```

### Go
```go
pool, _ := pgxpool.New(ctx, 
    "postgres://geouser:geopass@localhost:5432/geodb")
```

### psql (CLI)
```bash
psql -h localhost -p 5432 -U geouser -d geodb
```

---

## 📊 Basic SQL

### CRUD Operations

```sql
-- Create (Insert)
INSERT INTO users (name, email) VALUES ('John', 'john@example.com');

-- Read (Select)
SELECT * FROM users WHERE age > 25;

-- Update
UPDATE users SET age = 30 WHERE name = 'John';

-- Delete
DELETE FROM users WHERE id = 1;
```

### Common Queries

```sql
-- Filter
SELECT * FROM users WHERE age > 25 AND is_active = TRUE;

-- Sort
SELECT * FROM users ORDER BY age DESC;

-- Limit
SELECT * FROM users LIMIT 10 OFFSET 20;

-- Count
SELECT COUNT(*) FROM users;

-- Aggregate
SELECT AVG(age), MIN(age), MAX(age) FROM users;

-- Group By
SELECT category, COUNT(*) FROM products GROUP BY category;

-- HAVING (filter groups)
SELECT category, COUNT(*) FROM products 
GROUP BY category HAVING COUNT(*) > 5;
```

---

## 🔗 JOINs

```sql
-- INNER JOIN (matching rows only)
SELECT u.name, o.total 
FROM users u
INNER JOIN orders o ON u.id = o.user_id;

-- LEFT JOIN (all left rows + matching right)
SELECT u.name, COUNT(o.id) 
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.name;

-- Multiple JOINs
SELECT u.name, p.name, oi.quantity
FROM users u
INNER JOIN orders o ON u.id = o.user_id
INNER JOIN order_items oi ON o.id = oi.order_id
INNER JOIN products p ON oi.product_id = p.id;
```

---

## 🎯 Advanced SQL

### Subqueries

```sql
-- In WHERE
SELECT * FROM products 
WHERE price > (SELECT AVG(price) FROM products);

-- In FROM
SELECT category, avg_price FROM (
    SELECT category, AVG(price) as avg_price 
    FROM products GROUP BY category
) subquery WHERE avg_price > 100;
```

### CTEs (Common Table Expressions)

```sql
WITH expensive_products AS (
    SELECT * FROM products WHERE price > 100
)
SELECT category, COUNT(*) 
FROM expensive_products 
GROUP BY category;
```

### Window Functions

```sql
-- Row number
SELECT name, price, 
    ROW_NUMBER() OVER (PARTITION BY category ORDER BY price DESC) as rank
FROM products;

-- Running total
SELECT date, amount,
    SUM(amount) OVER (ORDER BY date) as running_total
FROM sales;
```

---

## 🗺️ PostGIS Basics

### Enable PostGIS

```sql
CREATE EXTENSION IF NOT EXISTS postgis;
SELECT PostGIS_Version();
```

### Create Spatial Table

```sql
CREATE TABLE locations (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200),
    location GEOMETRY(POINT, 4326)
);

CREATE INDEX idx_locations_geom ON locations USING GIST (location);
```

### Insert Points

```sql
-- Using ST_MakePoint (longitude, latitude)
INSERT INTO locations (name, location) VALUES (
    'Times Square',
    ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)
);

-- Using WKT (Well-Known Text)
INSERT INTO locations (name, location) VALUES (
    'Central Park',
    ST_GeomFromText('POINT(-73.9654 40.7829)', 4326)
);
```

---

## 📏 Distance Calculations

```sql
-- Distance in meters (accurate)
SELECT 
    name,
    ST_Distance(
        location::geography,
        ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography
    ) AS distance_meters
FROM locations
ORDER BY distance_meters;

-- Find within radius (fast!)
SELECT name FROM locations
WHERE ST_DWithin(
    location::geography,
    ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
    1000  -- 1000 meters
);
```

---

## 📍 Spatial Queries

### Nearest Neighbors

```sql
-- Find 5 nearest locations
SELECT name, location <-> ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326) AS dist
FROM locations
ORDER BY dist
LIMIT 5;
```

### Point in Polygon

```sql
-- Check if point is inside polygon
SELECT name FROM locations
WHERE ST_Within(
    location,
    ST_GeomFromText('POLYGON((...))', 4326)
);
```

### Buffer (Circle)

```sql
-- Create 500m buffer around point
SELECT ST_Buffer(
    ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
    500
)::geometry;
```

### Intersection

```sql
-- Find overlapping areas
SELECT ST_Intersection(geom1, geom2) FROM table1, table2;
```

### Contains

```sql
-- Find points inside area
SELECT p.name FROM points p, zones z
WHERE ST_Contains(z.boundary, p.location);
```

---

## 🎨 Geometry Functions

```sql
-- Get coordinates
SELECT ST_X(location) as lon, ST_Y(location) as lat FROM locations;

-- Convert to text
SELECT ST_AsText(location) FROM locations;

-- Convert to GeoJSON
SELECT ST_AsGeoJSON(location) FROM locations;

-- Calculate area (square meters)
SELECT ST_Area(boundary::geography) FROM zones;

-- Calculate length (meters)
SELECT ST_Length(path::geography) FROM routes;

-- Centroid (center point)
SELECT ST_Centroid(boundary) FROM zones;

-- Convex hull (boundary)
SELECT ST_ConvexHull(ST_Collect(location)) FROM locations;
```

---

## ⚡ Performance

### Indexes

```sql
-- B-tree index (regular columns)
CREATE INDEX idx_users_email ON users(email);

-- Spatial index (geometry columns)
CREATE INDEX idx_locations_geom ON locations USING GIST (location);

-- Partial index
CREATE INDEX idx_active_users ON users(email) WHERE is_active = TRUE;

-- Multi-column index
CREATE INDEX idx_users_name_email ON users(last_name, first_name);
```

### Query Optimization

```sql
-- Analyze query
EXPLAIN ANALYZE SELECT * FROM users WHERE email = 'john@example.com';

-- Use ST_DWithin instead of ST_Distance
-- BAD (slow)
SELECT * FROM locations 
WHERE ST_Distance(location::geography, $1::geography) < 1000;

-- GOOD (fast, uses index)
SELECT * FROM locations 
WHERE ST_DWithin(location::geography, $1::geography, 1000);
```

### Maintenance

```sql
-- Update statistics
ANALYZE users;

-- Rebuild indexes
REINDEX TABLE users;

-- Vacuum (clean up)
VACUUM ANALYZE users;
```

---

## 🔒 Transactions

```sql
BEGIN;

UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;

COMMIT;  -- Or ROLLBACK to undo
```

---

## 🛠️ Useful Commands

### psql Commands

```sql
\l              -- List databases
\c dbname       -- Connect to database
\dt             -- List tables
\d tablename    -- Describe table
\di             -- List indexes
\df             -- List functions
\q              -- Quit
```

### Docker Commands

```bash
# Start database
docker-compose up -d

# Stop database
docker-compose down

# View logs
docker-compose logs postgres

# Execute psql
docker exec -it geo-postgres psql -U geouser -d geodb
```

---

## 🔍 Common Patterns

### Pagination

```sql
SELECT * FROM products
ORDER BY id
LIMIT 20 OFFSET 40;  -- Page 3 (20 items per page)
```

### Search

```sql
-- Case-insensitive search
SELECT * FROM users WHERE name ILIKE '%john%';

-- Full-text search
SELECT * FROM articles 
WHERE to_tsvector('english', content) @@ to_tsquery('postgres & tutorial');
```

### Date/Time

```sql
-- Current timestamp
SELECT NOW();

-- Date arithmetic
SELECT * FROM orders 
WHERE created_at > NOW() - INTERVAL '7 days';

-- Format date
SELECT TO_CHAR(created_at, 'YYYY-MM-DD HH24:MI:SS') FROM orders;
```

### JSON

```sql
-- Query JSON
SELECT data->>'name' FROM users WHERE data->>'city' = 'NYC';

-- JSON contains
SELECT * FROM users WHERE data @> '{"active": true}';
```

---

## 🎯 SRIDs (Coordinate Systems)

- **4326** - WGS 84 (GPS, lat/long) - Most common
- **3857** - Web Mercator (Google Maps, OSM)
- **2163** - US National Atlas Equal Area

```sql
-- Transform between SRIDs
SELECT ST_Transform(location, 3857) FROM locations;

-- Set SRID
SELECT ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326);
```

---

## 📖 Data Types

### Common Types

```sql
INTEGER, BIGINT, SMALLINT          -- Integers
DECIMAL(10,2), NUMERIC(10,2)       -- Exact decimals
REAL, DOUBLE PRECISION             -- Floating point
VARCHAR(n), CHAR(n), TEXT          -- Strings
BOOLEAN                            -- True/False
DATE, TIME, TIMESTAMP              -- Date/Time
UUID                               -- Unique identifier
JSON, JSONB                        -- JSON data
```

### PostGIS Types

```sql
GEOMETRY(POINT, 4326)              -- Point
GEOMETRY(LINESTRING, 4326)         -- Line
GEOMETRY(POLYGON, 4326)            -- Polygon
GEOMETRY(MULTIPOINT, 4326)         -- Multiple points
GEOMETRY(MULTILINESTRING, 4326)    -- Multiple lines
GEOMETRY(MULTIPOLYGON, 4326)       -- Multiple polygons
GEOGRAPHY(POINT, 4326)             -- Accurate distances
```

---

## 💡 Pro Tips

1. **Always use spatial indexes** on geometry columns
2. **Use ST_DWithin** for radius searches (faster than ST_Distance)
3. **Geography type** for accurate real-world distances
4. **Parameterized queries** prevent SQL injection
5. **Connection pooling** for better performance
6. **EXPLAIN ANALYZE** to understand query performance
7. **Vacuum regularly** to maintain performance
8. **Use transactions** for related operations

---

## 🆘 Troubleshooting

### Connection issues
```bash
# Check if running
docker-compose ps

# Check logs
docker-compose logs postgres

# Restart
docker-compose restart postgres
```

### Slow queries
```sql
-- Find slow queries
SELECT pid, now() - query_start as duration, query
FROM pg_stat_activity
WHERE state = 'active'
ORDER BY duration DESC;

-- Kill slow query
SELECT pg_terminate_backend(pid);
```

### Disk space
```sql
-- Database size
SELECT pg_size_pretty(pg_database_size('geodb'));

-- Table sizes
SELECT 
    relname as table,
    pg_size_pretty(pg_total_relation_size(relid))
FROM pg_catalog.pg_statio_user_tables
ORDER BY pg_total_relation_size(relid) DESC;
```

---

**Print this and keep it handy!** 📋

