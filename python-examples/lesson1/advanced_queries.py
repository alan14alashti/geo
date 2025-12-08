"""
Lesson 1: Advanced Query Examples in Python
============================================

This example demonstrates more complex SQL queries:
- Pattern matching with LIKE
- Using IN operator
- Combining conditions (AND, OR)
- Aggregate functions
- Sorting and pagination
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from psycopg2 import Error

DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'geodb',
    'user': 'geouser',
    'password': 'geopass'
}


def get_connection():
    """Get database connection"""
    return psycopg2.connect(**DB_CONFIG)


def pattern_matching_examples():
    """Demonstrate LIKE operator for pattern matching"""
    print("\n📝 Pattern Matching with LIKE")
    print("-" * 60)
    
    queries = [
        ("Usernames starting with 'j'", 
         "SELECT username, email FROM users WHERE username LIKE 'j%'"),
        
        ("Emails from example.com",
         "SELECT username, email FROM users WHERE email LIKE '%@example.com'"),
        
        ("Names containing 'smith' (case-insensitive)",
         "SELECT username, full_name FROM users WHERE full_name ILIKE '%smith%'"),
    ]
    
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        for description, query in queries:
            print(f"\n{description}:")
            cursor.execute(query)
            results = cursor.fetchall()
            
            if results:
                for row in results:
                    print(f"  - {row}")
            else:
                print("  No results found")
    
    finally:
        cursor.close()
        conn.close()


def in_operator_examples():
    """Demonstrate IN operator"""
    print("\n📝 Using IN Operator")
    print("-" * 60)
    
    # Get users with specific usernames
    usernames = ['john_doe', 'jane_smith', 'bob_wilson']
    
    query = """
    SELECT username, email, age 
    FROM users 
    WHERE username IN %s
    ORDER BY username;
    """
    
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute(query, (tuple(usernames),))
        results = cursor.fetchall()
        
        print(f"Users with usernames in {usernames}:")
        for row in results:
            print(f"  - {row['username']:15s} | {row['email']:25s} | Age: {row['age']}")
    
    finally:
        cursor.close()
        conn.close()


def complex_conditions():
    """Demonstrate complex WHERE conditions"""
    print("\n📝 Complex WHERE Conditions")
    print("-" * 60)
    
    # AND condition
    print("\nUsers aged 25-32 AND active:")
    query1 = """
    SELECT username, age, is_active 
    FROM users 
    WHERE age BETWEEN 25 AND 32 AND is_active = TRUE
    ORDER BY age;
    """
    
    # OR condition
    print("\nUsers younger than 26 OR older than 33:")
    query2 = """
    SELECT username, age 
    FROM users 
    WHERE age < 26 OR age > 33
    ORDER BY age;
    """
    
    # Combined AND/OR
    print("\nActive users who are either young (<27) or old (>33):")
    query3 = """
    SELECT username, age, is_active 
    FROM users 
    WHERE is_active = TRUE AND (age < 27 OR age > 33)
    ORDER BY age;
    """
    
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        for query in [query1, query2, query3]:
            cursor.execute(query)
            results = cursor.fetchall()
            
            if results:
                for row in results:
                    print(f"  - {row}")
            else:
                print("  No results found")
            print()
    
    finally:
        cursor.close()
        conn.close()


def aggregate_functions():
    """Demonstrate aggregate functions"""
    print("\n📝 Aggregate Functions")
    print("-" * 60)
    
    queries = {
        "Total users": "SELECT COUNT(*) as count FROM users",
        "Average age": "SELECT AVG(age)::NUMERIC(10,2) as avg_age FROM users",
        "Minimum age": "SELECT MIN(age) as min_age FROM users",
        "Maximum age": "SELECT MAX(age) as max_age FROM users",
        "Sum of all ages": "SELECT SUM(age) as sum_ages FROM users",
    }
    
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        for description, query in queries.items():
            cursor.execute(query)
            result = cursor.fetchone()
            print(f"{description:20s}: {list(result.values())[0]}")
    
    finally:
        cursor.close()
        conn.close()


def sorting_and_pagination():
    """Demonstrate ORDER BY, LIMIT, and OFFSET"""
    print("\n📝 Sorting and Pagination")
    print("-" * 60)
    
    # Sort by age descending
    print("\nOldest 3 users:")
    query1 = """
    SELECT username, age 
    FROM users 
    ORDER BY age DESC 
    LIMIT 3;
    """
    
    # Sort by multiple columns
    print("\nUsers sorted by active status, then age:")
    query2 = """
    SELECT username, age, is_active 
    FROM users 
    ORDER BY is_active DESC, age ASC;
    """
    
    # Pagination (skip first 2, get next 3)
    print("\nUsers page 2 (skip 2, show 3):")
    query3 = """
    SELECT username, email 
    FROM users 
    ORDER BY id 
    LIMIT 3 OFFSET 2;
    """
    
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        for query in [query1, query2, query3]:
            cursor.execute(query)
            results = cursor.fetchall()
            
            for row in results:
                print(f"  - {row}")
            print()
    
    finally:
        cursor.close()
        conn.close()


def null_handling():
    """Demonstrate NULL value handling"""
    print("\n📝 Handling NULL Values")
    print("-" * 60)
    
    # Add a user with NULL age
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        # Insert user with NULL age
        insert_query = """
        INSERT INTO users (username, email, full_name, age)
        VALUES ('test_user', 'test@example.com', 'Test User', NULL)
        ON CONFLICT (username) DO NOTHING
        RETURNING username;
        """
        cursor.execute(insert_query)
        conn.commit()
        
        # Query users with NULL age
        print("\nUsers with unknown age (NULL):")
        cursor.execute("SELECT username, age FROM users WHERE age IS NULL")
        results = cursor.fetchall()
        for row in results:
            print(f"  - {row}")
        
        # Query users with known age
        print("\nUsers with known age (NOT NULL):")
        cursor.execute("SELECT username, age FROM users WHERE age IS NOT NULL ORDER BY age")
        results = cursor.fetchall()
        for row in results:
            print(f"  - {row}")
        
        # Use COALESCE to provide default value
        print("\nAll users with age (NULL shown as 0):")
        cursor.execute("SELECT username, COALESCE(age, 0) as age FROM users ORDER BY username")
        results = cursor.fetchall()
        for row in results:
            print(f"  - {row}")
        
        # Clean up
        cursor.execute("DELETE FROM users WHERE username = 'test_user'")
        conn.commit()
    
    finally:
        cursor.close()
        conn.close()


def main():
    """Main function"""
    print("=" * 80)
    print(" PostgreSQL Lesson 1: Advanced Queries in Python")
    print("=" * 80)
    
    try:
        pattern_matching_examples()
        in_operator_examples()
        complex_conditions()
        aggregate_functions()
        sorting_and_pagination()
        null_handling()
        
        print("\n" + "=" * 80)
        print(" ✅ All examples completed successfully!")
        print("=" * 80)
        
    except Error as e:
        print(f"\n❌ Error occurred: {e}")


if __name__ == "__main__":
    main()

