"""
Lesson 4: Advanced PostGIS - Complete Location Service
=======================================================

This example demonstrates:
1. Geofencing
2. Buffer zones
3. Route calculations
4. Clustering
5. Building a delivery service
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from psycopg2 import Error
import sys
from datetime import datetime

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


def create_geofences():
    """Create geofence zones"""
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS geofences (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                zone_type VARCHAR(50),
                boundary GEOMETRY(POLYGON, 4326),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_geofences_boundary 
            ON geofences USING GIST (boundary);
        """)
        
        # Insert sample geofence (Midtown Manhattan)
        cursor.execute("""
            INSERT INTO geofences (name, zone_type, boundary) VALUES
                ('Midtown Manhattan', 'delivery_zone', ST_SetSRID(ST_GeomFromText(
                    'POLYGON((
                        -73.9900 40.7500,
                        -73.9700 40.7500,
                        -73.9700 40.7650,
                        -73.9900 40.7650,
                        -73.9900 40.7500
                    ))'
                ), 4326))
            ON CONFLICT DO NOTHING;
        """)
        
        print("✓ Geofences created")


def check_geofence(lat, lon):
    """Check if location is in geofence"""
    print(f"\n📍 Checking geofence for location ({lat}, {lon})")
    print("-" * 80)
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            SELECT 
                g.name,
                g.zone_type,
                CASE 
                    WHEN ST_Within(
                        ST_SetSRID(ST_MakePoint(%s, %s), 4326),
                        g.boundary
                    ) THEN 'Inside'
                    ELSE 'Outside'
                END AS status,
                ROUND(ST_Distance(
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography,
                    g.boundary::geography
                )::numeric, 0) AS distance_to_boundary_m
            FROM geofences g;
        """, (lon, lat, lon, lat))
        
        results = cursor.fetchall()
        for row in results:
            print(f"{row['name']:25s} | {row['status']:10s} | "
                  f"Distance: {row['distance_to_boundary_m']:>6.0f}m")


def create_buffer_zones():
    """Create buffer zones around restaurants"""
    print("\n📍 Creating 500m buffer zones around restaurants")
    print("-" * 80)
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS restaurant_zones (
                id SERIAL PRIMARY KEY,
                restaurant_id INTEGER,
                restaurant_name VARCHAR(200),
                buffer_radius_m INTEGER,
                zone GEOMETRY(POLYGON, 4326)
            );
        """)
        
        cursor.execute("""
            TRUNCATE restaurant_zones;
            
            INSERT INTO restaurant_zones (restaurant_id, restaurant_name, buffer_radius_m, zone)
            SELECT 
                id,
                name,
                500 AS buffer_radius_m,
                ST_Buffer(location::geography, 500)::geometry
            FROM restaurants;
        """)
        
        cursor.execute("SELECT COUNT(*) as count FROM restaurant_zones;")
        count = cursor.fetchone()['count']
        print(f"✓ Created {count} buffer zones")


def find_restaurants_in_buffer(lat, lon, radius_m=1000):
    """Find restaurants within buffer of a location"""
    print(f"\n🍽️  Restaurants within {radius_m}m of ({lat}, {lon})")
    print("-" * 80)
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            WITH target_buffer AS (
                SELECT ST_Buffer(
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography,
                    %s
                )::geometry AS zone
            )
            SELECT 
                r.name,
                r.cuisine,
                r.rating,
                ROUND(ST_Distance(
                    r.location::geography,
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
                )::numeric, 0) AS distance_m
            FROM restaurants r, target_buffer tb
            WHERE ST_Within(r.location, tb.zone)
            ORDER BY distance_m;
        """, (lon, lat, radius_m, lon, lat))
        
        results = cursor.fetchall()
        
        if results:
            for row in results:
                stars = "⭐" * int(row['rating'])
                print(f"{row['name']:20s} | {row['cuisine']:12s} | "
                      f"{stars:10s} | {row['distance_m']:>5.0f}m")
        else:
            print(f"No restaurants found within {radius_m}m")


def cluster_restaurants():
    """Cluster restaurants by proximity"""
    print("\n🗂️  Restaurant Clusters (500m radius, min 2 points)")
    print("-" * 80)
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            WITH clusters AS (
                SELECT 
                    name,
                    cuisine,
                    ST_X(location) AS longitude,
                    ST_Y(location) AS latitude,
                    ST_ClusterDBSCAN(
                        location::geography, 
                        eps := 500,
                        minpoints := 2
                    ) OVER () AS cluster_id
                FROM restaurants
            )
            SELECT 
                cluster_id,
                COUNT(*) AS restaurant_count,
                STRING_AGG(name, ', ') AS restaurants
            FROM clusters
            WHERE cluster_id IS NOT NULL
            GROUP BY cluster_id
            ORDER BY cluster_id;
        """)
        
        results = cursor.fetchall()
        
        if results:
            for row in results:
                print(f"Cluster {row['cluster_id']}: {row['restaurant_count']} restaurants")
                print(f"  → {row['restaurants']}")
                print()
        else:
            print("No clusters found (restaurants too far apart)")


def calculate_delivery_fee(restaurant_id, delivery_lat, delivery_lon):
    """Calculate delivery fee based on distance"""
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            SELECT 
                name,
                ST_Distance(
                    location::geography,
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
                ) / 1000.0 AS distance_km
            FROM restaurants
            WHERE id = %s;
        """, (delivery_lon, delivery_lat, restaurant_id))
        
        result = cursor.fetchone()
        
        if not result:
            return None, None
        
        distance_km = float(result['distance_km'])
        
        # Pricing logic
        base_fee = 3.00
        per_km_fee = 1.50
        max_distance_km = 5.0
        
        if distance_km > max_distance_km:
            return result['name'], None  # Too far
        
        delivery_fee = base_fee + (distance_km * per_km_fee)
        
        return result['name'], {
            'distance_km': round(distance_km, 2),
            'delivery_fee': round(delivery_fee, 2),
            'eta_minutes': round(distance_km * 5, 0)  # ~12 km/h average
        }


def delivery_service_demo(customer_lat, customer_lon):
    """Demonstrate complete delivery service"""
    print(f"\n🚚 Delivery Service for location ({customer_lat}, {customer_lon})")
    print("=" * 90)
    
    with DatabaseConnection(DB_CONFIG) as cursor:
        # Find deliverable restaurants
        cursor.execute("""
            SELECT 
                id,
                name,
                cuisine,
                price_range,
                rating,
                ST_Distance(
                    location::geography,
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
                ) / 1000.0 AS distance_km
            FROM restaurants
            WHERE ST_DWithin(
                location::geography,
                ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography,
                5000  -- 5km max
            )
            ORDER BY distance_km;
        """, (customer_lon, customer_lat, customer_lon, customer_lat))
        
        restaurants = cursor.fetchall()
        
        if not restaurants:
            print("❌ No restaurants deliver to your location")
            return
        
        print(f"\n✅ {len(restaurants)} restaurants available for delivery:\n")
        print(f"{'Restaurant':<20} {'Cuisine':<12} {'Price':<6} {'Rating':<8} "
              f"{'Dist(km)':<10} {'Fee':<8} {'ETA(min)'}")
        print("-" * 90)
        
        for restaurant in restaurants:
            distance_km = float(restaurant['distance_km'])
            base_fee = 3.00
            per_km_fee = 1.50
            delivery_fee = base_fee + (distance_km * per_km_fee)
            eta_minutes = distance_km * 5  # ~12 km/h
            
            stars = "⭐" * int(restaurant['rating'])
            
            print(f"{restaurant['name']:<20} "
                  f"{restaurant['cuisine']:<12} "
                  f"{restaurant['price_range']:<6} "
                  f"{stars:<8} "
                  f"{distance_km:<10.2f} "
                  f"${delivery_fee:<7.2f} "
                  f"{eta_minutes:.0f}")


def find_nearest_driver(pickup_lat, pickup_lon):
    """Find nearest available driver (simulation)"""
    print(f"\n🚗 Finding nearest driver to ({pickup_lat}, {pickup_lon})")
    print("-" * 80)
    
    # Simulate some drivers
    with DatabaseConnection(DB_CONFIG) as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS drivers (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                vehicle_type VARCHAR(50),
                rating DECIMAL(3,2),
                is_available BOOLEAN DEFAULT TRUE,
                location GEOMETRY(POINT, 4326)
            );
        """)
        
        # Insert simulated drivers
        cursor.execute("""
            TRUNCATE drivers;
            INSERT INTO drivers (name, vehicle_type, rating, is_available, location) VALUES
                ('John Driver', 'Car', 4.8, TRUE, ST_SetSRID(ST_MakePoint(-73.9860, 40.7575), 4326)),
                ('Jane Courier', 'Bike', 4.9, TRUE, ST_SetSRID(ST_MakePoint(-73.9850, 40.7590), 4326)),
                ('Bob Delivery', 'Scooter', 4.7, TRUE, ST_SetSRID(ST_MakePoint(-73.9865, 40.7480), 4326)),
                ('Alice Express', 'Car', 4.9, FALSE, ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326));
        """)
        
        # Find nearest available driver
        cursor.execute("""
            SELECT 
                name,
                vehicle_type,
                rating,
                ROUND(ST_Distance(
                    location::geography,
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
                )::numeric, 0) AS distance_m,
                ROUND((ST_Distance(
                    location::geography,
                    ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
                ) / 12.0 / 60.0)::numeric, 1) AS eta_minutes
            FROM drivers
            WHERE is_available = TRUE
            ORDER BY location <-> ST_SetSRID(ST_MakePoint(%s, %s), 4326)
            LIMIT 3;
        """, (pickup_lon, pickup_lat, pickup_lon, pickup_lat, pickup_lon, pickup_lat))
        
        drivers = cursor.fetchall()
        
        print(f"Found {len(drivers)} available drivers:\n")
        for i, driver in enumerate(drivers, 1):
            stars = "⭐" * int(driver['rating'])
            print(f"{i}. {driver['name']:20s} | {driver['vehicle_type']:10s} | "
                  f"{stars} | {driver['distance_m']:>5.0f}m away | ETA: {driver['eta_minutes']}min")


def main():
    print("=" * 90)
    print(" PostgreSQL + PostGIS Lesson 4: Advanced Spatial Operations")
    print("=" * 90)
    
    try:
        print("\n1️⃣ Creating geofences...")
        create_geofences()
        
        print("\n2️⃣ Checking geofence status...")
        check_geofence(40.7580, -73.9855)  # Times Square
        check_geofence(40.7050, -74.0080)  # Outside zone
        
        print("\n3️⃣ Creating buffer zones...")
        create_buffer_zones()
        
        print("\n4️⃣ Finding restaurants in buffer...")
        find_restaurants_in_buffer(40.7580, -73.9855, radius_m=800)
        
        print("\n5️⃣ Clustering restaurants...")
        cluster_restaurants()
        
        print("\n6️⃣ Complete delivery service demo...")
        delivery_service_demo(40.7580, -73.9855)
        
        print("\n7️⃣ Finding nearest driver...")
        find_nearest_driver(40.7580, -73.9855)
        
        print("\n" + "=" * 90)
        print(" ✅ All advanced operations completed successfully!")
        print("=" * 90)
        print("\n🎉 Congratulations! You've completed the PostgreSQL + PostGIS course!")
        print("💡 Now go build amazing location-based applications!")
        
    except Error as e:
        print(f"\n❌ Error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

