"""
Lesson 3: PostGIS Introduction - Spatial Basics
================================================

This example demonstrates:
1. Creating spatial tables
2. Inserting geographic data (Points)
3. Querying spatial data
4. Distance calculations
5. Finding nearby locations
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


def verify_postgis():
    """Verify PostGIS is installed"""
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("SELECT PostGIS_Version();")
        version = cursor.fetchone()
        print(f"✓ PostGIS Version: {version['postgis_version']}")


def create_spatial_tables():
    """Create tables with spatial columns"""
    with DatabaseConnection(DB_CONFIG) as cursor:
        # Locations table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS locations (
                id SERIAL PRIMARY KEY,
                name VARCHAR(200) NOT NULL,
                description TEXT,
                location GEOMETRY(POINT, 4326),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_locations_geom 
            ON locations USING GIST (location);
        """)
        
        # Restaurants table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS restaurants (
                id SERIAL PRIMARY KEY,
                name VARCHAR(200) NOT NULL,
                cuisine VARCHAR(100),
                price_range VARCHAR(20),
                rating DECIMAL(3, 2),
                location GEOMETRY(POINT, 4326),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_restaurants_geom 
            ON restaurants USING GIST (location);
        """)
        
        print("✓ Spatial tables created successfully")


def insert_locations():
    """Insert famous NYC locations"""
    locations_data = [
        ('Times Square', 'Major commercial intersection', -73.9855, 40.7580),
        ('Central Park', 'Large public park', -73.9654, 40.7829),
        ('Empire State Building', 'Famous skyscraper', -73.9857, 40.7484),
        ('Statue of Liberty', 'National monument', -74.0445, 40.6892),
        ('Brooklyn Bridge', 'Historic bridge', -73.9969, 40.7061),
    ]
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        insert_query = """
        INSERT INTO locations (name, description, location)
        VALUES (%s, %s, ST_SetSRID(ST_MakePoint(%s, %s), 4326))
        ON CONFLICT DO NOTHING;
        """
        
        for location in locations_data:
            cursor.execute(insert_query, location)
        
        print(f"✓ Inserted {len(locations_data)} locations")


def insert_restaurants():
    """Insert sample restaurants"""
    restaurants_data = [
        ('Pizza Palace', 'Italian', '$$', 4.5, -73.9851, 40.7580),
        ('Sushi Central', 'Japanese', '$$$', 4.8, -73.9857, 40.7490),
        ('Burger Joint', 'American', '$', 4.2, -73.9865, 40.7585),
        ('Thai Garden', 'Thai', '$$', 4.6, -73.9700, 40.7600),
        ('French Bistro', 'French', '$$$$', 4.9, -73.9654, 40.7829),
        ('Mexican Cantina', 'Mexican', '$$', 4.4, -73.9870, 40.7575),
        ('Indian Spice', 'Indian', '$$', 4.7, -73.9860, 40.7482),
    ]
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        insert_query = """
        INSERT INTO restaurants (name, cuisine, price_range, rating, location)
        VALUES (%s, %s, %s, %s, ST_SetSRID(ST_MakePoint(%s, %s), 4326))
        ON CONFLICT DO NOTHING;
        """
        
        for restaurant in restaurants_data:
            cursor.execute(insert_query, restaurant)
        
        print(f"✓ Inserted {len(restaurants_data)} restaurants")


def query_all_locations():
    """Query all locations with coordinates"""
    print("\n📍 All Locations")
    print("-" * 80)
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            SELECT 
                name,
                description,
                ST_X(location) AS longitude,
                ST_Y(location) AS latitude,
                ST_AsText(location) AS wkt
            FROM locations
            ORDER BY name;
        """)
        
        results = cursor.fetchall()
        for row in results:
            print(f"{row['name']:25s} | "
                  f"({row['latitude']:.4f}, {row['longitude']:.4f})")


def calculate_distances():
    """Calculate distances from Times Square"""
    print("\n📏 Distances from Times Square")
    print("-" * 80)
    
    # Times Square coordinates
    times_square_lon, times_square_lat = -73.9855, 40.7580
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            SELECT 
                name,
                ROUND(ST_Distance(
                    location::geography,
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
                )::numeric, 0) AS distance_meters
            FROM locations
            WHERE name != 'Times Square'
            ORDER BY distance_meters;
        """, (times_square_lon, times_square_lat))
        
        results = cursor.fetchall()
        for row in results:
            distance_km = row['distance_meters'] / 1000
            print(f"{row['name']:25s} | {row['distance_meters']:>6.0f}m ({distance_km:.2f}km)")


def find_nearby_restaurants():
    """Find restaurants within 500m of Times Square"""
    print("\n🍽️  Restaurants within 500m of Times Square")
    print("-" * 80)
    
    times_square_lon, times_square_lat = -73.9855, 40.7580
    radius_meters = 500
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            SELECT 
                name,
                cuisine,
                price_range,
                rating,
                ROUND(ST_Distance(
                    location::geography,
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
                )::numeric, 0) AS distance_meters
            FROM restaurants
            WHERE ST_DWithin(
                location::geography,
                ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography,
                %s
            )
            ORDER BY distance_meters;
        """, (times_square_lon, times_square_lat, 
              times_square_lon, times_square_lat, radius_meters))
        
        results = cursor.fetchall()
        
        if results:
            for row in results:
                stars = "⭐" * int(row['rating'])
                print(f"{row['name']:20s} | {row['cuisine']:12s} | "
                      f"{row['price_range']:5s} | {stars:10s} | {row['distance_meters']:>4.0f}m")
        else:
            print(f"No restaurants found within {radius_meters}m")


def find_nearest_restaurants():
    """Find 3 nearest restaurants to Empire State Building"""
    print("\n🔍 3 Nearest Restaurants to Empire State Building")
    print("-" * 80)
    
    empire_lon, empire_lat = -73.9857, 40.7484
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            SELECT 
                name,
                cuisine,
                rating,
                ROUND(ST_Distance(
                    location::geography,
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
                )::numeric, 0) AS distance_meters
            FROM restaurants
            ORDER BY location <-> ST_SetSRID(ST_MakePoint(%s, %s), 4326)
            LIMIT 3;
        """, (empire_lon, empire_lat, empire_lon, empire_lat))
        
        results = cursor.fetchall()
        
        for i, row in enumerate(results, 1):
            print(f"{i}. {row['name']:20s} | {row['cuisine']:12s} | "
                  f"⭐ {row['rating']} | {row['distance_meters']:>4.0f}m away")


def restaurant_finder(latitude, longitude, radius_km=2, min_rating=4.0, max_price='$$'):
    """Complete restaurant finder with filters"""
    print(f"\n🎯 Restaurant Finder")
    print(f"Location: ({latitude}, {longitude})")
    print(f"Radius: {radius_km}km | Min Rating: {min_rating} | Max Price: {max_price}")
    print("-" * 90)
    
    price_order = {'$': 1, '$$': 2, '$$$': 3, '$$$$': 4}
    max_price_level = price_order.get(max_price, 4)
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            SELECT 
                name,
                cuisine,
                price_range,
                rating,
                ROUND(ST_Distance(
                    location::geography,
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
                )::numeric, 0) AS distance_meters
            FROM restaurants
            WHERE ST_DWithin(
                    location::geography,
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography,
                    %s
                )
                AND rating >= %s
            ORDER BY distance_meters, rating DESC;
        """, (longitude, latitude, longitude, latitude, radius_km * 1000, min_rating))
        
        results = cursor.fetchall()
        
        # Filter by price in Python (more flexible)
        filtered_results = [
            r for r in results 
            if price_order.get(r['price_range'], 4) <= max_price_level
        ]
        
        if filtered_results:
            for row in filtered_results:
                distance_km = row['distance_meters'] / 1000
                stars = "⭐" * int(row['rating'])
                print(f"{row['name']:20s} | {row['cuisine']:12s} | "
                      f"{row['price_range']:5s} | {stars:10s} | {distance_km:.2f}km")
        else:
            print("No restaurants found matching criteria")


def cleanup():
    """Drop tables"""
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("DROP TABLE IF EXISTS restaurants CASCADE;")
        cursor.execute("DROP TABLE IF EXISTS locations CASCADE;")
        print("\n✓ Tables dropped (cleanup)")


def main():
    print("=" * 80)
    print(" PostgreSQL + PostGIS Lesson 3: Spatial Basics in Python")
    print("=" * 80)
    
    try:
        print("\n1️⃣ Verifying PostGIS...")
        verify_postgis()
        
        print("\n2️⃣ Creating spatial tables...")
        create_spatial_tables()
        
        print("\n3️⃣ Inserting sample data...")
        insert_locations()
        insert_restaurants()
        
        print("\n4️⃣ Querying spatial data...")
        query_all_locations()
        calculate_distances()
        
        print("\n5️⃣ Finding nearby restaurants...")
        find_nearby_restaurants()
        find_nearest_restaurants()
        
        print("\n6️⃣ Restaurant finder with filters...")
        restaurant_finder(40.7580, -73.9855, radius_km=1.5, min_rating=4.5, max_price='$$')
        
        print("\n" + "=" * 80)
        print(" ✅ All operations completed successfully!")
        print("=" * 80)
        print("\n💡 Tip: Use tools like kepler.gl or QGIS to visualize this data!")
        
    except Error as e:
        print(f"\n❌ Error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

