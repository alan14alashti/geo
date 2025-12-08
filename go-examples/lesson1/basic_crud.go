package main

/*
Lesson 1: PostgreSQL Basics - CRUD Operations in Go
====================================================

This example demonstrates how to:
1. Connect to PostgreSQL using pgx
2. Create tables
3. Insert data (CREATE)
4. Query data (READ)
5. Update data (UPDATE)
6. Delete data (DELETE)
*/

import (
	"context"
	"fmt"
	"log"
	"os"
	"strings"
	"time"

	"github.com/jackc/pgx/v5"
	"github.com/jackc/pgx/v5/pgxpool"
)

// User represents a user in our database
type User struct {
	ID        int       `db:"id"`
	Username  string    `db:"username"`
	Email     string    `db:"email"`
	FullName  string    `db:"full_name"`
	Age       int       `db:"age"`
	IsActive  bool      `db:"is_active"`
	CreatedAt time.Time `db:"created_at"`
}

// UserStats represents user statistics
type UserStats struct {
	TotalUsers  int     `db:"total_users"`
	AverageAge  float64 `db:"average_age"`
	Youngest    int     `db:"youngest"`
	Oldest      int     `db:"oldest"`
	ActiveUsers int     `db:"active_users"`
}

const (
	dbHost     = "localhost"
	dbPort     = 5432
	dbUser     = "geouser"
	dbPassword = "geopass"
	dbName     = "geodb"
)

// getConnectionString builds the database connection string
func getConnectionString() string {
	return fmt.Sprintf("postgres://%s:%s@%s:%d/%s",
		dbUser, dbPassword, dbHost, dbPort, dbName)
}

// createPool creates a new connection pool
func createPool(ctx context.Context) (*pgxpool.Pool, error) {
	connString := getConnectionString()
	
	config, err := pgxpool.ParseConfig(connString)
	if err != nil {
		return nil, fmt.Errorf("unable to parse connection string: %w", err)
	}
	
	// Configure pool
	config.MaxConns = 10
	config.MinConns = 2
	
	pool, err := pgxpool.NewWithConfig(ctx, config)
	if err != nil {
		return nil, fmt.Errorf("unable to create connection pool: %w", err)
	}
	
	// Test connection
	if err := pool.Ping(ctx); err != nil {
		return nil, fmt.Errorf("unable to ping database: %w", err)
	}
	
	return pool, nil
}

// createUsersTable creates the users table
func createUsersTable(ctx context.Context, pool *pgxpool.Pool) error {
	query := `
	CREATE TABLE IF NOT EXISTS users (
		id SERIAL PRIMARY KEY,
		username VARCHAR(50) NOT NULL UNIQUE,
		email VARCHAR(100) NOT NULL UNIQUE,
		full_name VARCHAR(100),
		age INTEGER,
		is_active BOOLEAN DEFAULT TRUE,
		created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
	);`
	
	_, err := pool.Exec(ctx, query)
	if err != nil {
		return fmt.Errorf("failed to create table: %w", err)
	}
	
	fmt.Println("✓ Users table created successfully")
	return nil
}

// insertUsers inserts sample users into the database
func insertUsers(ctx context.Context, pool *pgxpool.Pool) error {
	query := `
	INSERT INTO users (username, email, full_name, age)
	VALUES ($1, $2, $3, $4)
	RETURNING id, username, created_at;`
	
	users := []struct {
		username string
		email    string
		fullName string
		age      int
	}{
		{"john_doe", "john@example.com", "John Doe", 30},
		{"jane_smith", "jane@example.com", "Jane Smith", 28},
		{"bob_wilson", "bob@example.com", "Bob Wilson", 35},
		{"alice_brown", "alice@example.com", "Alice Brown", 25},
		{"charlie_davis", "charlie@example.com", "Charlie Davis", 32},
	}
	
	for _, user := range users {
		var id int
		var username string
		var createdAt time.Time
		
		err := pool.QueryRow(ctx, query,
			user.username, user.email, user.fullName, user.age).
			Scan(&id, &username, &createdAt)
		
		if err != nil {
			// Check if it's a duplicate key error
			if pgErr, ok := err.(*pgx.PgError); ok && pgErr.Code == "23505" {
				fmt.Printf("⚠ User %s already exists, skipping...\n", user.username)
				continue
			}
			return fmt.Errorf("failed to insert user: %w", err)
		}
		
		fmt.Printf("✓ Inserted user: %s (ID: %d)\n", username, id)
	}
	
	return nil
}

// selectAllUsers queries and displays all users
func selectAllUsers(ctx context.Context, pool *pgxpool.Pool) error {
	query := "SELECT * FROM users ORDER BY id;"
	
	rows, err := pool.Query(ctx, query)
	if err != nil {
		return fmt.Errorf("failed to query users: %w", err)
	}
	defer rows.Close()
	
	users := []User{}
	for rows.Next() {
		var user User
		err := rows.Scan(
			&user.ID, &user.Username, &user.Email,
			&user.FullName, &user.Age, &user.IsActive, &user.CreatedAt,
		)
		if err != nil {
			return fmt.Errorf("failed to scan user: %w", err)
		}
		users = append(users, user)
	}
	
	if err := rows.Err(); err != nil {
		return fmt.Errorf("error iterating rows: %w", err)
	}
	
	fmt.Printf("\n📋 All Users (Total: %d)\n", len(users))
	fmt.Println(strings.Repeat("-", 80))
	for _, user := range users {
		fmt.Printf("ID: %3d | %-15s | %-20s | Age: %2d | Active: %t\n",
			user.ID, user.Username, user.FullName, user.Age, user.IsActive)
	}
	
	return nil
}

// selectUsersWithFilter queries users older than specified age
func selectUsersWithFilter(ctx context.Context, pool *pgxpool.Pool, minAge int) error {
	query := `
	SELECT username, email, age 
	FROM users 
	WHERE age > $1 
	ORDER BY age DESC;`
	
	rows, err := pool.Query(ctx, query, minAge)
	if err != nil {
		return fmt.Errorf("failed to query users: %w", err)
	}
	defer rows.Close()
	
	type UserBasic struct {
		Username string
		Email    string
		Age      int
	}
	
	users := []UserBasic{}
	for rows.Next() {
		var user UserBasic
		if err := rows.Scan(&user.Username, &user.Email, &user.Age); err != nil {
			return fmt.Errorf("failed to scan user: %w", err)
		}
		users = append(users, user)
	}
	
	fmt.Printf("\n🔍 Users older than %d (Found: %d)\n", minAge, len(users))
	fmt.Println(strings.Repeat("-", 60))
	for _, user := range users {
		fmt.Printf("%-15s | %-25s | Age: %d\n",
			user.Username, user.Email, user.Age)
	}
	
	return nil
}

// updateUser updates a user's age
func updateUser(ctx context.Context, pool *pgxpool.Pool, username string, newAge int) error {
	query := `
	UPDATE users 
	SET age = $1 
	WHERE username = $2
	RETURNING username, age;`
	
	var updatedUsername string
	var updatedAge int
	
	err := pool.QueryRow(ctx, query, newAge, username).Scan(&updatedUsername, &updatedAge)
	if err != nil {
		if err == pgx.ErrNoRows {
			fmt.Printf("\n⚠ User '%s' not found\n", username)
			return nil
		}
		return fmt.Errorf("failed to update user: %w", err)
	}
	
	fmt.Printf("\n✓ Updated %s's age to %d\n", updatedUsername, updatedAge)
	return nil
}

// deactivateUsers deactivates users older than specified age
func deactivateUsers(ctx context.Context, pool *pgxpool.Pool, maxAge int) error {
	query := `
	UPDATE users 
	SET is_active = FALSE 
	WHERE age > $1
	RETURNING username, age;`
	
	rows, err := pool.Query(ctx, query, maxAge)
	if err != nil {
		return fmt.Errorf("failed to deactivate users: %w", err)
	}
	defer rows.Close()
	
	type DeactivatedUser struct {
		Username string
		Age      int
	}
	
	deactivated := []DeactivatedUser{}
	for rows.Next() {
		var user DeactivatedUser
		if err := rows.Scan(&user.Username, &user.Age); err != nil {
			return fmt.Errorf("failed to scan user: %w", err)
		}
		deactivated = append(deactivated, user)
	}
	
	fmt.Printf("\n✓ Deactivated %d users older than %d\n", len(deactivated), maxAge)
	for _, user := range deactivated {
		fmt.Printf("  - %s (age %d)\n", user.Username, user.Age)
	}
	
	return nil
}

// deleteInactiveUsers deletes inactive users
func deleteInactiveUsers(ctx context.Context, pool *pgxpool.Pool) error {
	query := `
	DELETE FROM users 
	WHERE is_active = FALSE
	RETURNING username;`
	
	rows, err := pool.Query(ctx, query)
	if err != nil {
		return fmt.Errorf("failed to delete users: %w", err)
	}
	defer rows.Close()
	
	deleted := []string{}
	for rows.Next() {
		var username string
		if err := rows.Scan(&username); err != nil {
			return fmt.Errorf("failed to scan username: %w", err)
		}
		deleted = append(deleted, username)
	}
	
	fmt.Printf("\n✓ Deleted %d inactive users\n", len(deleted))
	for _, username := range deleted {
		fmt.Printf("  - %s\n", username)
	}
	
	return nil
}

// countUsers counts total users
func countUsers(ctx context.Context, pool *pgxpool.Pool) error {
	var count int
	err := pool.QueryRow(ctx, "SELECT COUNT(*) FROM users;").Scan(&count)
	if err != nil {
		return fmt.Errorf("failed to count users: %w", err)
	}
	
	fmt.Printf("\n📊 Total users in database: %d\n", count)
	return nil
}

// getUserStatistics gets statistics about users
func getUserStatistics(ctx context.Context, pool *pgxpool.Pool) error {
	query := `
	SELECT 
		COUNT(*) as total_users,
		AVG(age)::NUMERIC(10,2) as average_age,
		MIN(age) as youngest,
		MAX(age) as oldest,
		COUNT(CASE WHEN is_active THEN 1 END) as active_users
	FROM users;`
	
	var stats UserStats
	err := pool.QueryRow(ctx, query).Scan(
		&stats.TotalUsers,
		&stats.AverageAge,
		&stats.Youngest,
		&stats.Oldest,
		&stats.ActiveUsers,
	)
	if err != nil {
		return fmt.Errorf("failed to get statistics: %w", err)
	}
	
	fmt.Println("\n📊 User Statistics")
	fmt.Println(strings.Repeat("-", 40))
	fmt.Printf("Total Users:    %d\n", stats.TotalUsers)
	fmt.Printf("Average Age:    %.2f\n", stats.AverageAge)
	fmt.Printf("Youngest:       %d\n", stats.Youngest)
	fmt.Printf("Oldest:         %d\n", stats.Oldest)
	fmt.Printf("Active Users:   %d\n", stats.ActiveUsers)
	
	return nil
}

// dropUsersTable drops the users table
func dropUsersTable(ctx context.Context, pool *pgxpool.Pool) error {
	_, err := pool.Exec(ctx, "DROP TABLE IF EXISTS users CASCADE;")
	if err != nil {
		return fmt.Errorf("failed to drop table: %w", err)
	}
	
	fmt.Println("\n✓ Users table dropped")
	return nil
}

func main() {
	fmt.Println(strings.Repeat("=", 80))
	fmt.Println(" PostgreSQL Lesson 1: Basic CRUD Operations in Go")
	fmt.Println(strings.Repeat("=", 80))
	
	ctx := context.Background()
	
	// Create connection pool
	pool, err := createPool(ctx)
	if err != nil {
		log.Fatalf("Failed to create connection pool: %v", err)
	}
	defer pool.Close()
	
	fmt.Println("✓ Connected to PostgreSQL")
	
	// Run all examples
	steps := []struct {
		name string
		fn   func(context.Context, *pgxpool.Pool) error
	}{
		{"Creating users table", func(ctx context.Context, p *pgxpool.Pool) error {
			return createUsersTable(ctx, p)
		}},
		{"Inserting users", func(ctx context.Context, p *pgxpool.Pool) error {
			return insertUsers(ctx, p)
		}},
		{"Reading all users", func(ctx context.Context, p *pgxpool.Pool) error {
			return selectAllUsers(ctx, p)
		}},
		{"Filtering users", func(ctx context.Context, p *pgxpool.Pool) error {
			return selectUsersWithFilter(ctx, p, 28)
		}},
		{"Counting users", func(ctx context.Context, p *pgxpool.Pool) error {
			return countUsers(ctx, p)
		}},
		{"Getting statistics", func(ctx context.Context, p *pgxpool.Pool) error {
			return getUserStatistics(ctx, p)
		}},
		{"Updating user", func(ctx context.Context, p *pgxpool.Pool) error {
			return updateUser(ctx, p, "john_doe", 31)
		}},
		{"Deactivating users", func(ctx context.Context, p *pgxpool.Pool) error {
			return deactivateUsers(ctx, p, 33)
		}},
		{"Reading all users (after update)", func(ctx context.Context, p *pgxpool.Pool) error {
			return selectAllUsers(ctx, p)
		}},
		{"Deleting inactive users", func(ctx context.Context, p *pgxpool.Pool) error {
			return deleteInactiveUsers(ctx, p)
		}},
		{"Final user list", func(ctx context.Context, p *pgxpool.Pool) error {
			return selectAllUsers(ctx, p)
		}},
	}
	
	for i, step := range steps {
		fmt.Printf("\n%d️⃣ %s...\n", i+1, step.name)
		if err := step.fn(ctx, pool); err != nil {
			log.Fatalf("❌ Error in step '%s': %v", step.name, err)
		}
	}
	
	fmt.Println("\n" + strings.Repeat("=", 80))
	fmt.Println(" ✅ All operations completed successfully!")
	fmt.Println(strings.Repeat("=", 80))
}

