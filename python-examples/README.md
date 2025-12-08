# Python Examples for PostgreSQL & PostGIS

This directory contains Python code examples for all lessons.

## Setup

### 1. Create Virtual Environment

```bash
cd python-examples
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running Examples

### Lesson 1: PostgreSQL Basics

```bash
# Basic CRUD operations
python lesson1/basic_crud.py

# Advanced queries
python lesson1/advanced_queries.py
```

### Lesson 2: Intermediate PostgreSQL

```bash
# JOINs and relations
python lesson2/joins_and_relations.py

# CTEs and subqueries
python lesson2/ctes_and_subqueries.py
```

### Lesson 3: PostGIS Introduction

```bash
# Spatial basics
python lesson3/spatial_basics.py
```

### Lesson 4: Advanced PostGIS

```bash
# Advanced spatial operations
python lesson4/advanced_spatial.py
```

## Key Libraries

### psycopg2
PostgreSQL adapter for Python. Most popular and mature library.

```python
import psycopg2
from psycopg2.extras import RealDictCursor

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="geodb",
    user="geouser",
    password="geopass"
)
cursor = conn.cursor(cursor_factory=RealDictCursor)

cursor.execute("SELECT * FROM users")
results = cursor.fetchall()

conn.close()
```

### GeoAlchemy2
SQLAlchemy extension for spatial databases (used in advanced examples).

```python
from geoalchemy2 import Geometry
from sqlalchemy import Column, Integer, String

class Location(Base):
    __tablename__ = 'locations'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    location = Column(Geometry('POINT', srid=4326))
```

## Code Patterns

### Connection Management

Always use context managers for automatic cleanup:

```python
class DatabaseConnection:
    def __init__(self, config):
        self.config = config
    
    def __enter__(self):
        self.conn = psycopg2.connect(**self.config)
        self.cursor = self.conn.cursor(cursor_factory=RealDictCursor)
        return self.cursor
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.conn.rollback()
        else:
            self.conn.commit()
        self.cursor.close()
        self.conn.close()

# Usage
with DatabaseConnection(DB_CONFIG) as cursor:
    cursor.execute("SELECT * FROM users")
    results = cursor.fetchall()
```

### Parameterized Queries

Always use parameterized queries to prevent SQL injection:

```python
# GOOD ✓
cursor.execute("SELECT * FROM users WHERE age > %s", (25,))

# BAD ✗ (SQL injection risk!)
age = 25
cursor.execute(f"SELECT * FROM users WHERE age > {age}")
```

### Error Handling

```python
from psycopg2 import Error

try:
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
except Error as e:
    print(f"Database error: {e}")
```

## Common Issues

### Issue: Connection refused

**Check if database is running:**
```bash
docker-compose ps
```

**Check connection parameters:**
```python
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'geodb',
    'user': 'geouser',
    'password': 'geopass'
}
```

### Issue: Import errors

**Make sure virtual environment is activated:**
```bash
# You should see (venv) in your prompt
pip list  # Check installed packages
```

**Reinstall if needed:**
```bash
pip install --upgrade -r requirements.txt
```

### Issue: Encoding errors

**Set encoding in connection:**
```python
conn = psycopg2.connect(
    **DB_CONFIG,
    client_encoding='utf8'
)
```

## Best Practices

1. ✅ Use virtual environments
2. ✅ Use context managers for connections
3. ✅ Always use parameterized queries
4. ✅ Handle exceptions properly
5. ✅ Use RealDictCursor for dictionary results
6. ✅ Close connections when done
7. ✅ Use connection pooling for production

## Next Steps

1. Run each example
2. Modify the code and experiment
3. Complete the exercises in lesson READMEs
4. Build your own projects

Happy coding! 🐍

