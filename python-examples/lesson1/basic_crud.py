"""
Lesson 1: PostgreSQL Basics - CRUD Operations in Python
========================================================

This example demonstrates how to:
1. Connect to PostgreSQL
2. Create tables
3. Insert data (CREATE)
4. Query data (READ)
5. Update data (UPDATE)
6. Delete data (DELETE)
"""

import psycopg2
from psycopg2 import sql, Error
from psycopg2.extras import RealDictCursor
from typing import List, Dict, Optional
import sys

# Database connection parameters
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'geodb',
    'user': 'geouser',
    'password': 'geopass'
}


class DatabaseConnection:
    """Context manager for database connections"""
    
    def __init__(self, config: dict):
        self.config = config
        self.conn = None
        self.cursor = None
    
    def __enter__(self):
        try:
            self.conn = psycopg2.connect(**self.config)
            self.cursor = self.conn.cursor(cursor_factory=RealDictCursor)
            return self.cursor
        except Error as e:
            print(f"Error connecting to database: {e}")
            sys.exit(1)
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.conn.rollback()
            print(f"Transaction rolled back due to error: {exc_val}")
        else:
            self.conn.commit()
        
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()


def create_users_table():
    """Create the users table"""
    create_table_query = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(50) NOT NULL UNIQUE,
        email VARCHAR(100) NOT NULL UNIQUE,
        full_name VARCHAR(100),
        age INTEGER,
        is_active BOOLEAN DEFAULT TRUE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(create_table_query)
        print("✓ Users table created successfully")


def insert_users():
    """Insert sample users into the database"""
    insert_query = """
    INSERT INTO users (username, email, full_name, age)
    VALUES (%s, %s, %s, %s)
    RETURNING id, username, created_at;
    """
    
    users_data = [
        ('john_doe', 'john@example.com', 'John Doe', 30),
        ('jane_smith', 'jane@example.com', 'Jane Smith', 28),
        ('bob_wilson', 'bob@example.com', 'Bob Wilson', 35),
        ('alice_brown', 'alice@example.com', 'Alice Brown', 25),
        ('charlie_davis', 'charlie@example.com', 'Charlie Davis', 32),
    ]
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        for user in users_data:
            try:
                cursor.execute(insert_query, user)
                result = cursor.fetchone()
                print(f"✓ Inserted user: {result['username']} (ID: {result['id']})")
            except Error as e:
                if 'duplicate key' in str(e):
                    print(f"⚠ User {user[0]} already exists, skipping...")
                else:
                    raise


def select_all_users():
    """Query and display all users"""
    select_query = "SELECT * FROM users ORDER BY id;"
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(select_query)
        users = cursor.fetchall()
        
        print(f"\n📋 All Users (Total: {len(users)})")
        print("-" * 80)
        for user in users:
            print(f"ID: {user['id']:3d} | {user['username']:15s} | "
                  f"{user['full_name']:20s} | Age: {user['age']:2d} | "
                  f"Active: {user['is_active']}")


def select_users_with_filter(min_age: int):
    """Query users older than specified age"""
    select_query = """
    SELECT username, email, age 
    FROM users 
    WHERE age > %s 
    ORDER BY age DESC;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(select_query, (min_age,))
        users = cursor.fetchall()
        
        print(f"\n🔍 Users older than {min_age} (Found: {len(users)})")
        print("-" * 60)
        for user in users:
            print(f"{user['username']:15s} | {user['email']:25s} | Age: {user['age']}")


def update_user(username: str, new_age: int):
    """Update a user's age"""
    update_query = """
    UPDATE users 
    SET age = %s 
    WHERE username = %s
    RETURNING username, age;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(update_query, (new_age, username))
        result = cursor.fetchone()
        
        if result:
            print(f"\n✓ Updated {result['username']}'s age to {result['age']}")
        else:
            print(f"\n⚠ User '{username}' not found")


def deactivate_users(max_age: int):
    """Deactivate users older than specified age"""
    update_query = """
    UPDATE users 
    SET is_active = FALSE 
    WHERE age > %s
    RETURNING username, age;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(update_query, (max_age,))
        deactivated = cursor.fetchall()
        
        print(f"\n✓ Deactivated {len(deactivated)} users older than {max_age}")
        for user in deactivated:
            print(f"  - {user['username']} (age {user['age']})")


def delete_inactive_users():
    """Delete inactive users"""
    delete_query = """
    DELETE FROM users 
    WHERE is_active = FALSE
    RETURNING username;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(delete_query)
        deleted = cursor.fetchall()
        
        print(f"\n✓ Deleted {len(deleted)} inactive users")
        for user in deleted:
            print(f"  - {user['username']}")


def count_users():
    """Count total users"""
    count_query = "SELECT COUNT(*) as total FROM users;"
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(count_query)
        result = cursor.fetchone()
        print(f"\n📊 Total users in database: {result['total']}")


def get_user_statistics():
    """Get statistics about users"""
    stats_query = """
    SELECT 
        COUNT(*) as total_users,
        AVG(age)::NUMERIC(10,2) as average_age,
        MIN(age) as youngest,
        MAX(age) as oldest,
        COUNT(CASE WHEN is_active THEN 1 END) as active_users
    FROM users;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(stats_query)
        stats = cursor.fetchone()
        
        print("\n📊 User Statistics")
        print("-" * 40)
        print(f"Total Users:    {stats['total_users']}")
        print(f"Average Age:    {stats['average_age']}")
        print(f"Youngest:       {stats['youngest']}")
        print(f"Oldest:         {stats['oldest']}")
        print(f"Active Users:   {stats['active_users']}")


def drop_users_table():
    """Drop the users table (cleanup)"""
    drop_query = "DROP TABLE IF EXISTS users CASCADE;"
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(drop_query)
        print("\n✓ Users table dropped")


def main():
    """Main function demonstrating all CRUD operations"""
    print("=" * 80)
    print(" PostgreSQL Lesson 1: Basic CRUD Operations in Python")
    print("=" * 80)
    
    try:
        # Create table
        print("\n1️⃣ Creating users table...")
        create_users_table()
        
        # Insert data (CREATE)
        print("\n2️⃣ Inserting users...")
        insert_users()
        
        # Select all (READ)
        print("\n3️⃣ Reading all users...")
        select_all_users()
        
        # Select with filter (READ)
        print("\n4️⃣ Filtering users...")
        select_users_with_filter(min_age=28)
        
        # Count users
        count_users()
        
        # Get statistics
        get_user_statistics()
        
        # Update single user (UPDATE)
        print("\n5️⃣ Updating user...")
        update_user('john_doe', 31)
        
        # Update multiple users (UPDATE)
        print("\n6️⃣ Deactivating users...")
        deactivate_users(max_age=33)
        
        # View results after update
        select_all_users()
        
        # Delete (DELETE)
        print("\n7️⃣ Deleting inactive users...")
        delete_inactive_users()
        
        # Final view
        select_all_users()
        
        print("\n" + "=" * 80)
        print(" ✅ All operations completed successfully!")
        print("=" * 80)
        
    except Error as e:
        print(f"\n❌ Error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

