"""
Lesson 2: Intermediate PostgreSQL - JOINs and Relations
=======================================================

This example demonstrates:
1. Creating related tables with foreign keys
2. Different types of JOINs (INNER, LEFT, RIGHT, FULL)
3. Multiple JOINs
4. Aggregate functions with GROUP BY
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from psycopg2 import Error
import sys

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


def create_schema():
    """Create e-commerce schema"""
    queries = [
        """
        CREATE TABLE IF NOT EXISTS categories (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL UNIQUE,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS products (
            id SERIAL PRIMARY KEY,
            name VARCHAR(200) NOT NULL,
            description TEXT,
            price DECIMAL(10, 2) NOT NULL CHECK (price >= 0),
            category_id INTEGER NOT NULL,
            stock INTEGER DEFAULT 0 CHECK (stock >= 0),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS orders (
            id SERIAL PRIMARY KEY,
            customer_name VARCHAR(100) NOT NULL,
            customer_email VARCHAR(100) NOT NULL,
            order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            total_amount DECIMAL(10, 2) DEFAULT 0,
            status VARCHAR(20) DEFAULT 'pending'
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS order_items (
            id SERIAL PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL CHECK (quantity > 0),
            unit_price DECIMAL(10, 2) NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE RESTRICT
        );
        """
    ]
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        for query in queries:
            cursor.execute(query)
        print("✓ Schema created successfully")


def insert_sample_data():
    """Insert sample data"""
    with DatabaseConnection(DB_CONFIG) as cursor:
        # Insert categories
        cursor.execute("""
            INSERT INTO categories (name, description) VALUES
                ('Electronics', 'Electronic devices and accessories'),
                ('Books', 'Physical and digital books'),
                ('Clothing', 'Apparel and fashion items'),
                ('Home & Garden', 'Home improvement and gardening')
            ON CONFLICT (name) DO NOTHING;
        """)
        
        # Insert products
        cursor.execute("""
            INSERT INTO products (name, description, price, category_id, stock) VALUES
                ('Laptop', 'High-performance laptop', 999.99, 1, 50),
                ('Smartphone', 'Latest model smartphone', 699.99, 1, 100),
                ('USB Cable', 'USB-C cable 2m', 12.99, 1, 500),
                ('Python Programming', 'Learn Python the hard way', 29.99, 2, 200),
                ('PostgreSQL Book', 'Mastering PostgreSQL', 39.99, 2, 150),
                ('T-Shirt', 'Cotton t-shirt', 19.99, 3, 300),
                ('Garden Hose', '50ft garden hose', 24.99, 4, 75)
            ON CONFLICT DO NOTHING;
        """)
        
        # Insert sample orders
        cursor.execute("""
            INSERT INTO orders (customer_name, customer_email, total_amount, status)
            VALUES 
                ('Alice Johnson', 'alice@example.com', 1012.98, 'completed'),
                ('Bob Smith', 'bob@example.com', 69.98, 'pending')
            ON CONFLICT DO NOTHING
            RETURNING id;
        """)
        
        # Get order IDs
        cursor.execute("SELECT id FROM orders ORDER BY id LIMIT 2")
        order_ids = [row['id'] for row in cursor.fetchall()]
        
        if len(order_ids) >= 2:
            # Insert order items
            cursor.execute("""
                INSERT INTO order_items (order_id, product_id, quantity, unit_price)
                VALUES 
                    (%s, 1, 1, 999.99),
                    (%s, 3, 1, 12.99),
                    (%s, 2, 2, 29.99)
                ON CONFLICT DO NOTHING;
            """, (order_ids[0], order_ids[0], order_ids[1]))
        
        print("✓ Sample data inserted")


def demonstrate_inner_join():
    """Demonstrate INNER JOIN"""
    print("\n📋 INNER JOIN: Products with Categories")
    print("-" * 80)
    
    query = """
    SELECT 
        p.name AS product_name,
        p.price,
        p.stock,
        c.name AS category_name
    FROM products p
    INNER JOIN categories c ON p.category_id = c.id
    ORDER BY c.name, p.price DESC;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        
        for row in results:
            print(f"{row['category_name']:15s} | "
                  f"{row['product_name']:25s} | "
                  f"${row['price']:>7.2f} | "
                  f"Stock: {row['stock']:>3d}")


def demonstrate_left_join():
    """Demonstrate LEFT JOIN"""
    print("\n📋 LEFT JOIN: All Categories (even without products)")
    print("-" * 80)
    
    query = """
    SELECT 
        c.name AS category_name,
        COUNT(p.id) AS product_count,
        COALESCE(SUM(p.stock), 0) AS total_stock,
        COALESCE(AVG(p.price)::NUMERIC(10,2), 0) AS avg_price
    FROM categories c
    LEFT JOIN products p ON c.id = p.category_id
    GROUP BY c.id, c.name
    ORDER BY product_count DESC;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        
        for row in results:
            print(f"{row['category_name']:20s} | "
                  f"Products: {row['product_count']:>2d} | "
                  f"Stock: {row['total_stock']:>4d} | "
                  f"Avg Price: ${row['avg_price']:>7.2f}")


def demonstrate_multiple_joins():
    """Demonstrate multiple JOINs"""
    print("\n📋 Multiple JOINs: Complete Order Details")
    print("-" * 80)
    
    query = """
    SELECT 
        o.id AS order_id,
        o.customer_name,
        o.status,
        p.name AS product_name,
        c.name AS category_name,
        oi.quantity,
        oi.unit_price,
        (oi.quantity * oi.unit_price) AS line_total
    FROM orders o
    INNER JOIN order_items oi ON o.id = oi.order_id
    INNER JOIN products p ON oi.product_id = p.id
    INNER JOIN categories c ON p.category_id = c.id
    ORDER BY o.id, oi.id;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        
        current_order = None
        for row in results:
            if current_order != row['order_id']:
                if current_order is not None:
                    print()
                current_order = row['order_id']
                print(f"\nOrder #{row['order_id']} - {row['customer_name']} ({row['status']})")
                print("-" * 70)
            
            print(f"  {row['product_name']:25s} | "
                  f"{row['category_name']:15s} | "
                  f"Qty: {row['quantity']:>2d} | "
                  f"${row['unit_price']:>7.2f} | "
                  f"Total: ${row['line_total']:>8.2f}")


def demonstrate_group_by():
    """Demonstrate GROUP BY with aggregates"""
    print("\n📊 GROUP BY: Category Statistics")
    print("-" * 80)
    
    query = """
    SELECT 
        c.name AS category,
        COUNT(p.id) AS product_count,
        SUM(p.stock) AS total_stock,
        AVG(p.price)::NUMERIC(10,2) AS avg_price,
        MIN(p.price) AS min_price,
        MAX(p.price) AS max_price,
        SUM(p.stock * p.price)::NUMERIC(10,2) AS inventory_value
    FROM categories c
    LEFT JOIN products p ON c.id = p.category_id
    GROUP BY c.id, c.name
    ORDER BY inventory_value DESC NULLS LAST;
    """
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute(query)
        results = cursor.fetchall()
        
        print(f"{'Category':<20} {'Count':<8} {'Stock':<8} {'Avg $':<10} {'Min $':<10} {'Max $':<10} {'Value $'}")
        print("-" * 90)
        
        for row in results:
            print(f"{row['category']:<20} "
                  f"{row['product_count']:<8} "
                  f"{row['total_stock'] or 0:<8} "
                  f"{row['avg_price'] or 0:<10.2f} "
                  f"{row['min_price'] or 0:<10.2f} "
                  f"{row['max_price'] or 0:<10.2f} "
                  f"{row['inventory_value'] or 0:.2f}")


def cleanup():
    """Drop all tables"""
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            DROP TABLE IF EXISTS order_items CASCADE;
            DROP TABLE IF EXISTS orders CASCADE;
            DROP TABLE IF EXISTS products CASCADE;
            DROP TABLE IF EXISTS categories CASCADE;
        """)
        print("\n✓ Tables dropped (cleanup)")


def main():
    print("=" * 80)
    print(" PostgreSQL Lesson 2: JOINs and Relations in Python")
    print("=" * 80)
    
    try:
        print("\n1️⃣ Creating schema...")
        create_schema()
        
        print("\n2️⃣ Inserting sample data...")
        insert_sample_data()
        
        print("\n3️⃣ Demonstrating JOINs...")
        demonstrate_inner_join()
        demonstrate_left_join()
        demonstrate_multiple_joins()
        
        print("\n4️⃣ Demonstrating GROUP BY...")
        demonstrate_group_by()
        
        print("\n" + "=" * 80)
        print(" ✅ All operations completed successfully!")
        print("=" * 80)
        
    except Error as e:
        print(f"\n❌ Error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

