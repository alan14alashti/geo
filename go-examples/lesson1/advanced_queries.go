package main

/*
Lesson 1: Advanced Query Examples in Go
========================================

This example demonstrates more complex SQL queries:
- Pattern matching with LIKE
- Using IN operator
- Combining conditions (AND, OR)
- Aggregate functions
- Sorting and pagination
*/

import (
	"context"
	"fmt"
	"log"
	"strings"

	"github.com/jackc/pgx/v5/pgxpool"
)

const (
	dbHost     = "localhost"
	dbPort     = 5432
	dbUser     = "geouser"
	dbPassword = "geopass"
	dbName     = "geodb"
)

func getConnectionString() string {
	return fmt.Sprintf("postgres://%s:%s@%s:%d/%s",
		dbUser, dbPassword, dbHost, dbPort, dbName)
}

func createPool(ctx context.Context) (*pgxpool.Pool, error) {
	pool, err := pgxpool.New(ctx, getConnectionString())
	if err != nil {
		return nil, err
	}
	if err := pool.Ping(ctx); err != nil {
		return nil, err
	}
	return pool, nil
}

// patternMatchingExamples demonstrates LIKE operator
func patternMatchingExamples(ctx context.Context, pool *pgxpool.Pool) error {
	fmt.Println("\n📝 Pattern Matching with LIKE")
	fmt.Println(strings.Repeat("-", 60))
	
	queries := []struct {
		description string
		query       string
	}{
		{
			"Usernames starting with 'j'",
			"SELECT username, email FROM users WHERE username LIKE 'j%'",
		},
		{
			"Emails from example.com",
			"SELECT username, email FROM users WHERE email LIKE '%@example.com'",
		},
		{
			"Names containing 'smith' (case-insensitive)",
			"SELECT username, full_name FROM users WHERE full_name ILIKE '%smith%'",
		},
	}
	
	for _, q := range queries {
		fmt.Printf("\n%s:\n", q.description)
		
		rows, err := pool.Query(ctx, q.query)
		if err != nil {
			return err
		}
		
		found := false
		for rows.Next() {
			found = true
			var col1, col2 string
			if err := rows.Scan(&col1, &col2); err != nil {
				rows.Close()
				return err
			}
			fmt.Printf("  - %s | %s\n", col1, col2)
		}
		rows.Close()
		
		if !found {
			fmt.Println("  No results found")
		}
	}
	
	return nil
}

// inOperatorExamples demonstrates IN operator
func inOperatorExamples(ctx context.Context, pool *pgxpool.Pool) error {
	fmt.Println("\n📝 Using IN Operator")
	fmt.Println(strings.Repeat("-", 60))
	
	usernames := []string{"john_doe", "jane_smith", "bob_wilson"}
	
	query := `
	SELECT username, email, age 
	FROM users 
	WHERE username = ANY($1)
	ORDER BY username;`
	
	rows, err := pool.Query(ctx, query, usernames)
	if err != nil {
		return err
	}
	defer rows.Close()
	
	fmt.Printf("Users with usernames in %v:\n", usernames)
	for rows.Next() {
		var username, email string
		var age int
		if err := rows.Scan(&username, &email, &age); err != nil {
			return err
		}
		fmt.Printf("  - %-15s | %-25s | Age: %d\n", username, email, age)
	}
	
	return nil
}

// complexConditions demonstrates complex WHERE conditions
func complexConditions(ctx context.Context, pool *pgxpool.Pool) error {
	fmt.Println("\n📝 Complex WHERE Conditions")
	fmt.Println(strings.Repeat("-", 60))
	
	queries := []struct {
		description string
		query       string
	}{
		{
			"\nUsers aged 25-32 AND active:",
			`SELECT username, age, is_active 
			 FROM users 
			 WHERE age BETWEEN 25 AND 32 AND is_active = TRUE
			 ORDER BY age;`,
		},
		{
			"\nUsers younger than 26 OR older than 33:",
			`SELECT username, age 
			 FROM users 
			 WHERE age < 26 OR age > 33
			 ORDER BY age;`,
		},
		{
			"\nActive users who are either young (<27) or old (>33):",
			`SELECT username, age, is_active 
			 FROM users 
			 WHERE is_active = TRUE AND (age < 27 OR age > 33)
			 ORDER BY age;`,
		},
	}
	
	for _, q := range queries {
		fmt.Println(q.description)
		
		rows, err := pool.Query(ctx, q.query)
		if err != nil {
			return err
		}
		
		found := false
		for rows.Next() {
			found = true
			var cols []interface{}
			vals, err := rows.Values()
			if err != nil {
				rows.Close()
				return err
			}
			cols = vals
			fmt.Printf("  - %v\n", cols)
		}
		rows.Close()
		
		if !found {
			fmt.Println("  No results found")
		}
		fmt.Println()
	}
	
	return nil
}

// aggregateFunctions demonstrates aggregate functions
func aggregateFunctions(ctx context.Context, pool *pgxpool.Pool) error {
	fmt.Println("\n📝 Aggregate Functions")
	fmt.Println(strings.Repeat("-", 60))
	
	type Stat struct {
		name  string
		query string
	}
	
	stats := []Stat{
		{"Total users", "SELECT COUNT(*) FROM users"},
		{"Average age", "SELECT AVG(age)::NUMERIC(10,2) FROM users"},
		{"Minimum age", "SELECT MIN(age) FROM users"},
		{"Maximum age", "SELECT MAX(age) FROM users"},
		{"Sum of all ages", "SELECT SUM(age) FROM users"},
	}
	
	for _, stat := range stats {
		var result interface{}
		err := pool.QueryRow(ctx, stat.query).Scan(&result)
		if err != nil {
			return err
		}
		fmt.Printf("%-20s: %v\n", stat.name, result)
	}
	
	return nil
}

// sortingAndPagination demonstrates ORDER BY, LIMIT, and OFFSET
func sortingAndPagination(ctx context.Context, pool *pgxpool.Pool) error {
	fmt.Println("\n📝 Sorting and Pagination")
	fmt.Println(strings.Repeat("-", 60))
	
	// Sort by age descending
	fmt.Println("\nOldest 3 users:")
	query1 := `
	SELECT username, age 
	FROM users 
	ORDER BY age DESC 
	LIMIT 3;`
	
	rows, err := pool.Query(ctx, query1)
	if err != nil {
		return err
	}
	
	for rows.Next() {
		var username string
		var age int
		if err := rows.Scan(&username, &age); err != nil {
			rows.Close()
			return err
		}
		fmt.Printf("  - %s (age %d)\n", username, age)
	}
	rows.Close()
	
	// Sort by multiple columns
	fmt.Println("\nUsers sorted by active status, then age:")
	query2 := `
	SELECT username, age, is_active 
	FROM users 
	ORDER BY is_active DESC, age ASC;`
	
	rows, err = pool.Query(ctx, query2)
	if err != nil {
		return err
	}
	
	for rows.Next() {
		var username string
		var age int
		var isActive bool
		if err := rows.Scan(&username, &age, &isActive); err != nil {
			rows.Close()
			return err
		}
		fmt.Printf("  - %-15s | Age: %2d | Active: %t\n", username, age, isActive)
	}
	rows.Close()
	
	// Pagination
	fmt.Println("\nUsers page 2 (skip 2, show 3):")
	query3 := `
	SELECT username, email 
	FROM users 
	ORDER BY id 
	LIMIT 3 OFFSET 2;`
	
	rows, err = pool.Query(ctx, query3)
	if err != nil {
		return err
	}
	
	for rows.Next() {
		var username, email string
		if err := rows.Scan(&username, &email); err != nil {
			rows.Close()
			return err
		}
		fmt.Printf("  - %s | %s\n", username, email)
	}
	rows.Close()
	
	return nil
}

// nullHandling demonstrates NULL value handling
func nullHandling(ctx context.Context, pool *pgxpool.Pool) error {
	fmt.Println("\n📝 Handling NULL Values")
	fmt.Println(strings.Repeat("-", 60))
	
	// Insert user with NULL age
	insertQuery := `
	INSERT INTO users (username, email, full_name, age)
	VALUES ('test_user', 'test@example.com', 'Test User', NULL)
	ON CONFLICT (username) DO NOTHING
	RETURNING username;`
	
	_, err := pool.Exec(ctx, insertQuery)
	if err != nil {
		return err
	}
	
	// Query users with NULL age
	fmt.Println("\nUsers with unknown age (NULL):")
	rows, err := pool.Query(ctx, "SELECT username, age FROM users WHERE age IS NULL")
	if err != nil {
		return err
	}
	
	for rows.Next() {
		var username string
		var age *int
		if err := rows.Scan(&username, &age); err != nil {
			rows.Close()
			return err
		}
		fmt.Printf("  - %s | age: %v\n", username, age)
	}
	rows.Close()
	
	// Query users with known age
	fmt.Println("\nUsers with known age (NOT NULL):")
	rows, err = pool.Query(ctx, "SELECT username, age FROM users WHERE age IS NOT NULL ORDER BY age")
	if err != nil {
		return err
	}
	
	for rows.Next() {
		var username string
		var age int
		if err := rows.Scan(&username, &age); err != nil {
			rows.Close()
			return err
		}
		fmt.Printf("  - %s | age: %d\n", username, age)
	}
	rows.Close()
	
	// Use COALESCE
	fmt.Println("\nAll users with age (NULL shown as 0):")
	rows, err = pool.Query(ctx, "SELECT username, COALESCE(age, 0) as age FROM users ORDER BY username")
	if err != nil {
		return err
	}
	
	for rows.Next() {
		var username string
		var age int
		if err := rows.Scan(&username, &age); err != nil {
			rows.Close()
			return err
		}
		fmt.Printf("  - %s | age: %d\n", username, age)
	}
	rows.Close()
	
	// Clean up
	_, err = pool.Exec(ctx, "DELETE FROM users WHERE username = 'test_user'")
	return err
}

func main() {
	fmt.Println(strings.Repeat("=", 80))
	fmt.Println(" PostgreSQL Lesson 1: Advanced Queries in Go")
	fmt.Println(strings.Repeat("=", 80))
	
	ctx := context.Background()
	
	pool, err := createPool(ctx)
	if err != nil {
		log.Fatalf("Failed to create connection pool: %v", err)
	}
	defer pool.Close()
	
	fmt.Println("✓ Connected to PostgreSQL")
	
	examples := []struct {
		name string
		fn   func(context.Context, *pgxpool.Pool) error
	}{
		{"Pattern Matching", patternMatchingExamples},
		{"IN Operator", inOperatorExamples},
		{"Complex Conditions", complexConditions},
		{"Aggregate Functions", aggregateFunctions},
		{"Sorting and Pagination", sortingAndPagination},
		{"NULL Handling", nullHandling},
	}
	
	for _, example := range examples {
		if err := example.fn(ctx, pool); err != nil {
			log.Fatalf("❌ Error in %s: %v", example.name, err)
		}
	}
	
	fmt.Println("\n" + strings.Repeat("=", 80))
	fmt.Println(" ✅ All examples completed successfully!")
	fmt.Println(strings.Repeat("=", 80))
}

