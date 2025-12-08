# Go Examples for PostgreSQL & PostGIS

This directory contains Go code examples for all lessons.

## Setup

### 1. Initialize Modules

```bash
cd go-examples
go mod download
```

### 2. Verify Go Version

```bash
go version  # Should be 1.19 or higher
```

## Running Examples

### Lesson 1: PostgreSQL Basics

```bash
cd lesson1

# Basic CRUD operations
go run basic_crud.go

# Advanced queries
go run advanced_queries.go
```

### Lesson 2: Intermediate PostgreSQL

```bash
cd lesson2

# JOINs and relations
go run joins_and_relations.go

# CTEs and subqueries
go run ctes_and_subqueries.go
```

### Lesson 3: PostGIS Introduction

```bash
cd lesson3

# Spatial basics
go run spatial_basics.go
```

### Lesson 4: Advanced PostGIS

```bash
cd lesson4

# Advanced spatial operations
go run advanced_spatial.go
```

## Key Libraries

### pgx/v5
High-performance PostgreSQL driver and toolkit for Go.

```go
import (
    "context"
    "github.com/jackc/pgx/v5"
    "github.com/jackc/pgx/v5/pgxpool"
)

// Connection pool
pool, err := pgxpool.New(ctx, 
    "postgres://geouser:geopass@localhost:5432/geodb")
defer pool.Close()

// Query single row
var name string
err = pool.QueryRow(ctx, "SELECT name FROM users WHERE id = $1", 1).Scan(&name)

// Query multiple rows
rows, err := pool.Query(ctx, "SELECT * FROM users")
defer rows.Close()

for rows.Next() {
    var user User
    err := rows.Scan(&user.ID, &user.Name, &user.Email)
    // ...
}
```

## Code Patterns

### Connection Pooling

Always use connection pools for better performance:

```go
func createPool(ctx context.Context) (*pgxpool.Pool, error) {
    connString := "postgres://geouser:geopass@localhost:5432/geodb"
    
    config, err := pgxpool.ParseConfig(connString)
    if err != nil {
        return nil, err
    }
    
    // Configure pool
    config.MaxConns = 10
    config.MinConns = 2
    
    pool, err := pgxpool.NewWithConfig(ctx, config)
    if err != nil {
        return nil, err
    }
    
    return pool, nil
}
```

### Parameterized Queries

Always use placeholders ($1, $2, etc.) to prevent SQL injection:

```go
// GOOD ✓
age := 25
rows, err := pool.Query(ctx, "SELECT * FROM users WHERE age > $1", age)

// BAD ✗ (SQL injection risk!)
query := fmt.Sprintf("SELECT * FROM users WHERE age > %d", age)
rows, err := pool.Query(ctx, query)
```

### Scanning Results

```go
type User struct {
    ID       int
    Name     string
    Email    string
    Age      int
    IsActive bool
}

// Scan single row
var user User
err := pool.QueryRow(ctx, query).Scan(
    &user.ID,
    &user.Name,
    &user.Email,
    &user.Age,
    &user.IsActive,
)

// Scan multiple rows
rows, err := pool.Query(ctx, query)
defer rows.Close()

var users []User
for rows.Next() {
    var user User
    err := rows.Scan(&user.ID, &user.Name, &user.Email, &user.Age, &user.IsActive)
    if err != nil {
        return err
    }
    users = append(users, user)
}
```

### Error Handling

```go
import (
    "github.com/jackc/pgx/v5"
    "github.com/jackc/pgx/v5/pgconn"
)

// Check for specific errors
err := pool.QueryRow(ctx, query).Scan(&user)
if err != nil {
    if err == pgx.ErrNoRows {
        // No rows found
        return nil, ErrUserNotFound
    }
    return nil, err
}

// Check for PostgreSQL errors
var pgErr *pgconn.PgError
if errors.As(err, &pgErr) {
    if pgErr.Code == "23505" {  // unique_violation
        return ErrDuplicateKey
    }
}
```

### Context and Timeouts

```go
// With timeout
ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
defer cancel()

rows, err := pool.Query(ctx, "SELECT * FROM users")

// With cancellation
ctx, cancel := context.WithCancel(context.Background())
defer cancel()

// Cancel on signal
go func() {
    <-sigChan
    cancel()
}()
```

## Project Structure

```
go-examples/
├── go.mod                 # Module definition
├── go.sum                 # Dependency checksums
├── lesson1/
│   ├── basic_crud.go
│   └── advanced_queries.go
├── lesson2/
│   ├── joins_and_relations.go
│   └── ctes_and_subqueries.go
├── lesson3/
│   └── spatial_basics.go
└── lesson4/
    └── advanced_spatial.go
```

## Common Issues

### Issue: Connection refused

**Check if database is running:**
```bash
docker-compose ps
```

### Issue: Module errors

**Clean and download:**
```bash
go clean -modcache
go mod tidy
go mod download
```

### Issue: Type conversion errors

**Go is strongly typed. Ensure types match:**
```go
// Wrong
var age int
err := pool.QueryRow(ctx, query).Scan(&age)  // If DB has BIGINT

// Right
var age int64
err := pool.QueryRow(ctx, query).Scan(&age)
```

### Issue: Context deadline exceeded

**Increase timeout:**
```go
ctx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
defer cancel()
```

## Best Practices

1. ✅ Use connection pools
2. ✅ Always use context
3. ✅ Use parameterized queries ($1, $2, etc.)
4. ✅ Handle errors properly
5. ✅ Close rows with defer
6. ✅ Use prepared statements for repeated queries
7. ✅ Use transactions for multiple operations

## Performance Tips

### Prepared Statements

```go
// For frequently executed queries
stmt := pool.QueryRow(ctx, "SELECT * FROM users WHERE id = $1")

// Reuse multiple times
for id := range userIDs {
    var user User
    err := stmt.Scan(&user, id)
}
```

### Batch Operations

```go
batch := &pgx.Batch{}
for _, user := range users {
    batch.Queue("INSERT INTO users (name, email) VALUES ($1, $2)", 
        user.Name, user.Email)
}

results := pool.SendBatch(ctx, batch)
defer results.Close()
```

### Connection Pool Tuning

```go
config.MaxConns = 25              // Maximum connections
config.MinConns = 5               // Minimum idle connections
config.MaxConnLifetime = time.Hour
config.MaxConnIdleTime = 30 * time.Minute
```

## Next Steps

1. Run each example
2. Modify the code and experiment
3. Complete the exercises in lesson READMEs
4. Build your own projects

Happy coding! 🚀

