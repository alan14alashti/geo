"""
Lesson 2: CTEs and Subqueries
==============================

This example demonstrates:
1. Subqueries in WHERE, SELECT, and FROM
2. Common Table Expressions (CTEs)
3. Multiple CTEs
4. Recursive CTEs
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


class DatabaseConnection:
    def __init__(self, config: dict):
        self.config = config
        self.conn = None
        self.cursor = None
    
    def __enter__(self):
        self.conn = psycopg2.connect(**self.config)
        self.cursor = self.conn.cursor(cursor_factory=RealDictCursor)
        return self.cursor
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.conn.rollback()
        else:
            self.conn.commit()
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()


def subquery_in_where():
    """Subquery in WHERE clause"""
    print("\n📝 Subquery in WHERE: Products above average price")
    print("-" * 80)
    
    query = """
    SELECT 
        p.name,
        p.price,
        (SELECT AVG(price)::NUMERIC(10,2) FROM products) AS avg_price
    FROM products p
    WHERE p.price > (SELECT AVG(price) FROM products)
    ORDER BY p.price DESC;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        
        for row in results:
            print(f"{row['name']:30s} | ${row['price']:>7.2f} | Avg: ${row['avg_price']:>7.2f}")


def subquery_in_select():
    """Subquery in SELECT (scalar subquery)"""
    print("\n📝 Subquery in SELECT: Products with category average")
    print("-" * 80)
    
    query = """
    SELECT 
        p.name,
        p.price,
        c.name AS category,
        (SELECT AVG(price)::NUMERIC(10,2) 
         FROM products p2 
         WHERE p2.category_id = p.category_id) AS category_avg
    FROM products p
    INNER JOIN categories c ON p.category_id = c.id
    ORDER BY c.name, p.price DESC;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        
        current_category = None
        for row in results:
            if current_category != row['category']:
                if current_category:
                    print()
                current_category = row['category']
                print(f"\n{row['category']} (Avg: ${row['category_avg']})")
                print("-" * 60)
            
            above_below = "↑" if row['price'] > row['category_avg'] else "↓"
            print(f"  {above_below} {row['name']:30s} ${row['price']:>7.2f}")


def correlated_subquery():
    """Correlated subquery"""
    print("\n📝 Correlated Subquery: Most expensive product per category")
    print("-" * 80)
    
    query = """
    SELECT 
        p1.name,
        p1.price,
        c.name AS category
    FROM products p1
    INNER JOIN categories c ON p1.category_id = c.id
    WHERE p1.price = (
        SELECT MAX(p2.price)
        FROM products p2
        WHERE p2.category_id = p1.category_id
    )
    ORDER BY p1.price DESC;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        
        for row in results:
            print(f"{row['category']:20s} | {row['name']:30s} | ${row['price']:>7.2f}")


def basic_cte():
    """Basic Common Table Expression"""
    print("\n📝 Basic CTE: Products above category average")
    print("-" * 80)
    
    query = """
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
        c.name AS category,
        cs.avg_price::NUMERIC(10,2) AS category_avg
    FROM products p
    INNER JOIN categories c ON p.category_id = c.id
    INNER JOIN category_stats cs ON p.category_id = cs.category_id
    WHERE p.price > cs.avg_price
    ORDER BY c.name, p.price DESC;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        
        for row in results:
            print(f"{row['category']:15s} | "
                  f"{row['name']:30s} | "
                  f"${row['price']:>7.2f} > ${row['category_avg']:>7.2f}")


def multiple_ctes():
    """Multiple CTEs"""
    print("\n📝 Multiple CTEs: Complex product analysis")
    print("-" * 80)
    
    query = """
    WITH 
    expensive_products AS (
        SELECT * FROM products WHERE price > 50
    ),
    category_totals AS (
        SELECT 
            category_id,
            COUNT(*) AS total_count,
            SUM(stock) AS total_stock,
            AVG(price)::NUMERIC(10,2) AS avg_price
        FROM products
        GROUP BY category_id
    )
    SELECT 
        c.name AS category,
        COUNT(ep.id) AS expensive_count,
        ct.total_count,
        ct.avg_price,
        ct.total_stock
    FROM categories c
    LEFT JOIN expensive_products ep ON c.id = ep.category_id
    INNER JOIN category_totals ct ON c.id = ct.category_id
    GROUP BY c.id, c.name, ct.total_count, ct.avg_price, ct.total_stock
    ORDER BY expensive_count DESC;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        
        print(f"{'Category':<20} {'Expensive':<12} {'Total':<8} {'Avg $':<10} {'Stock'}")
        print("-" * 70)
        
        for row in results:
            print(f"{row['category']:<20} "
                  f"{row['expensive_count']:<12} "
                  f"{row['total_count']:<8} "
                  f"{row['avg_price']:<10.2f} "
                  f"{row['total_stock']}")


def recursive_cte():
    """Recursive CTE for hierarchical data"""
    print("\n📝 Recursive CTE: Number sequence (1 to 10)")
    print("-" * 80)
    
    query = """
    WITH RECURSIVE numbers AS (
        -- Base case
        SELECT 1 AS n
        
        UNION ALL
        
        -- Recursive case
        SELECT n + 1
        FROM numbers
        WHERE n < 10
    )
    SELECT n, n * n AS square, n * n * n AS cube
    FROM numbers;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        
        print(f"{'N':<5} {'Square':<10} {'Cube'}")
        print("-" * 30)
        
        for row in results:
            print(f"{row['n']:<5} {row['square']:<10} {row['cube']}")


def main():
    print("=" * 80)
    print(" PostgreSQL Lesson 2: CTEs and Subqueries in Python")
    print("=" * 80)
    
    try:
        subquery_in_where()
        subquery_in_select()
        correlated_subquery()
        basic_cte()
        multiple_ctes()
        recursive_cte()
        
        print("\n" + "=" * 80)
        print(" ✅ All examples completed successfully!")
        print("=" * 80)
        
    except Error as e:
        print(f"\n❌ Error occurred: {e}")


if __name__ == "__main__":
    main()

