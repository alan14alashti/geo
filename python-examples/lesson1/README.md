# Lesson 1 - Python Examples

This directory contains Python code examples for PostgreSQL basics.

## Setup

1. **Create virtual environment:**
```bash
cd python-examples
python -m venv venv
```

2. **Activate virtual environment:**

Windows:
```bash
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Running the Examples

### Basic CRUD Operations

```bash
python lesson1/basic_crud.py
```

This script demonstrates:
- Creating tables
- Inserting data
- Querying data with filters
- Updating records
- Deleting records
- Getting statistics

### Advanced Examples

```bash
python lesson1/advanced_queries.py
```

This script shows:
- Complex WHERE clauses
- Sorting and limiting results
- Pattern matching with LIKE
- Using IN operator
- Aggregate functions

## Key Python Libraries

- **psycopg2**: PostgreSQL adapter for Python
- **psycopg2.extras.RealDictCursor**: Returns results as dictionaries
- **contextlib**: For connection management

## Important Notes

1. Always use parameterized queries (`%s`) to prevent SQL injection
2. Use context managers for automatic connection cleanup
3. Handle exceptions properly
4. Close connections when done

## Common Issues

**Connection refused:**
- Make sure PostgreSQL is running: `docker-compose ps`
- Check connection parameters in the script

**Import errors:**
- Make sure virtual environment is activated
- Reinstall packages: `pip install -r requirements.txt`

## Next Steps

After completing these examples, move on to Lesson 2 Python examples!

