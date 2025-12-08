# Lesson 1 - Go Examples

This directory contains Go code examples for PostgreSQL basics.

## Setup

1. **Initialize Go modules:**
```bash
cd go-examples
go mod download
```

2. **Verify dependencies:**
```bash
go mod tidy
```

## Running the Examples

### Basic CRUD Operations

```bash
cd lesson1
go run basic_crud.go
```

This program demonstrates:
- Creating tables
- Inserting data
- Querying data with filters
- Updating records
- Deleting records
- Getting statistics

### Advanced Queries

```bash
cd lesson1
go run advanced_queries.go
```

This program shows:
- Pattern matching with LIKE
- Using IN operator
- Complex WHERE conditions
- Aggregate functions
- Sorting and pagination

## Key Go Libraries

- **pgx/v5**: High-performance PostgreSQL driver
- **pgxpool**: Connection pooling for better performance
- **context**: For timeout and cancellation

## Code Structure

```go
// Create connection pool
pool, err := pgxpool.NewWithConfig(ctx, config)

// Execute query
_, err = pool.Exec(ctx, query, args...)

// Query single row
err = pool.QueryRow(ctx, query, args...).Scan(&vars...)

// Query multiple rows
rows, err := pool.Query(ctx, query, args...)
defer rows.Close()
for rows.Next() {
    // Scan rows
}
```

## Important Notes

1. Always use parameterized queries (`$1`, `$2`, etc.) to prevent SQL injection
2. Use context for timeouts and cancellation
3. Close rows with `defer rows.Close()`
4. Use connection pools for better performance
5. Handle errors properly

## Common Issues

**Connection refused:**
- Make sure PostgreSQL is running: `docker-compose ps`
- Check connection parameters

**Import errors:**
- Run: `go mod tidy`
- Ensure Go 1.19+: `go version`

**Type errors:**
- Go is strongly typed; ensure Scan() variables match query columns
- Use proper types (int, string, bool, time.Time, etc.)

## Next Steps

After completing these examples, move on to Lesson 2 Go examples!

