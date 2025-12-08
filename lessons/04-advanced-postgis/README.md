# Lesson 4: Advanced PostGIS

Welcome to the final lesson! Let's explore advanced PostGIS features and build complete location-based applications.

## 📖 What You'll Learn

1. Advanced spatial operations
2. Geofencing and polygon queries
3. Route optimization and paths
4. Spatial aggregation and clustering
5. Performance optimization
6. Building a complete location service

## 🎯 Learning Objectives

By the end of this lesson, you will be able to:
- ✅ Perform complex spatial operations
- ✅ Implement geofencing
- ✅ Calculate optimal routes
- ✅ Create heatmaps and clusters
- ✅ Optimize spatial queries
- ✅ Build production-ready location services

---

## Part 1: Advanced Geometry Operations

### Buffers

Create zones around geometries.

```sql
-- Create 500m buffer around a point
SELECT ST_Buffer(
    ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
    500  -- meters
)::geometry AS buffer_zone;

-- Find all restaurants in the buffer
WITH buffer_zone AS (
    SELECT ST_Buffer(
        ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
        1000
    )::geometry AS geom
)
SELECT r.name, r.cuisine
FROM restaurants r, buffer_zone bz
WHERE ST_Within(r.location, bz.geom);
```

### Intersection

Find where geometries overlap.

```sql
-- Create two overlapping zones
WITH zone1 AS (
    SELECT ST_Buffer(
        ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
        1000
    )::geometry AS geom
),
zone2 AS (
    SELECT ST_Buffer(
        ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326)::geography,
        1000
    )::geometry AS geom
)
SELECT 
    ST_Area(ST_Intersection(z1.geom, z2.geom)::geography) AS overlap_area_sqm
FROM zone1 z1, zone2 z2;
```

### Union

Combine multiple geometries.

```sql
-- Merge all restaurant buffer zones into one area
SELECT ST_Union(
    ST_Buffer(location::geography, 500)::geometry
) AS combined_service_area
FROM restaurants;
```

### Convex Hull

Create the smallest convex polygon containing all points.

```sql
-- Find the boundary of all restaurants
SELECT ST_ConvexHull(
    ST_Collect(location)
) AS restaurant_district
FROM restaurants;
```

### Centroid

Find the center point of a geometry.

```sql
-- Find center of a group of locations
SELECT ST_Centroid(
    ST_Collect(location)
) AS center_point
FROM restaurants
WHERE cuisine = 'Italian';
```

---

## Part 2: Geofencing

Geofencing detects when points enter/exit defined areas.

### Creating Geofence Zones

```sql
CREATE TABLE geofences (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    zone_type VARCHAR(50),
    boundary GEOMETRY(POLYGON, 4326),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_geofences_boundary ON geofences USING GIST (boundary);

-- Insert Manhattan geofence (simplified)
INSERT INTO geofences (name, zone_type, boundary) VALUES
    ('Manhattan Downtown', 'city_zone', ST_SetSRID(ST_GeomFromText(
        'POLYGON((
            -74.0200 40.7000,
            -73.9700 40.7000,
            -73.9700 40.7500,
            -74.0200 40.7500,
            -74.0200 40.7000
        ))'
    ), 4326));
```

### Checking Point in Geofence

```sql
-- Check if location is in any geofence
SELECT 
    g.name,
    g.zone_type,
    CASE 
        WHEN ST_Within(
            ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326),
            g.boundary
        ) THEN 'Inside'
        ELSE 'Outside'
    END AS status
FROM geofences g;
```

### Finding All Points in Geofence

```sql
-- Find all restaurants in geofence
SELECT 
    r.name,
    r.cuisine,
    g.name AS geofence_name
FROM restaurants r
INNER JOIN geofences g ON ST_Within(r.location, g.boundary)
ORDER BY g.name, r.name;
```

### Distance to Geofence Boundary

```sql
-- How far is location from geofence boundary?
SELECT 
    g.name AS geofence,
    CASE 
        WHEN ST_Within(
            ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326),
            g.boundary
        ) 
        THEN 'Inside - ' || ROUND(ST_Distance(
            ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
            ST_Boundary(g.boundary)::geography
        )::numeric, 0) || 'm from edge'
        ELSE 'Outside - ' || ROUND(ST_Distance(
            ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
            g.boundary::geography
        )::numeric, 0) || 'm away'
    END AS status
FROM geofences g;
```

---

## Part 3: Routes and Paths

### Creating Route Table

```sql
CREATE TABLE routes (
    id SERIAL PRIMARY KEY,
    route_name VARCHAR(100),
    path GEOMETRY(LINESTRING, 4326),
    distance_meters NUMERIC,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_routes_path ON routes USING GIST (path);
```

### Calculating Route Length

```sql
-- Insert a route and calculate its length
INSERT INTO routes (route_name, path, distance_meters)
SELECT 
    'Times Square to Empire State',
    ST_MakeLine(ARRAY[
        ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326),
        ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326)
    ]),
    ST_Distance(
        ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
        ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326)::geography
    )
RETURNING *;
```

### Nearest Point on Route

```sql
-- Find closest point on route to a location
WITH user_location AS (
    SELECT ST_SetSRID(ST_MakePoint(-73.9850, 40.7500), 4326) AS point
)
SELECT 
    r.route_name,
    ST_AsText(ST_ClosestPoint(r.path, ul.point)) AS closest_point,
    ST_Distance(
        r.path::geography,
        ul.point::geography
    ) AS distance_to_route
FROM routes r, user_location ul;
```

### Points Along Route

```sql
-- Generate points every 100m along a route
SELECT 
    route_name,
    ST_AsText(
        ST_LineInterpolatePoint(
            path,
            generate_series(0, 1, 0.1)::numeric
        )
    ) AS waypoint
FROM routes;
```

---

## Part 4: Spatial Aggregation and Analysis

### Density Analysis

```sql
-- Count restaurants in grid cells
WITH grid AS (
    SELECT 
        ST_MakeEnvelope(
            -74.0 + (x * 0.01),
            40.7 + (y * 0.01),
            -74.0 + ((x + 1) * 0.01),
            40.7 + ((y + 1) * 0.01),
            4326
        ) AS cell,
        x, y
    FROM generate_series(0, 9) x,
         generate_series(0, 9) y
)
SELECT 
    g.x,
    g.y,
    COUNT(r.id) AS restaurant_count
FROM grid g
LEFT JOIN restaurants r ON ST_Within(r.location, g.cell)
GROUP BY g.x, g.y
HAVING COUNT(r.id) > 0
ORDER BY restaurant_count DESC;
```

### K-Nearest Neighbors (KNN)

```sql
-- Find 5 nearest restaurants to each location
SELECT 
    l.name AS location,
    r.name AS restaurant,
    r.cuisine,
    ROUND(ST_Distance(
        l.location::geography,
        r.location::geography
    )::numeric, 0) AS distance_m
FROM locations l
CROSS JOIN LATERAL (
    SELECT id, name, cuisine, location
    FROM restaurants
    ORDER BY location <-> l.location
    LIMIT 5
) r
ORDER BY l.name, distance_m;
```

### Clustering with DBSCAN

```sql
-- Cluster restaurants by location
SELECT 
    name,
    cuisine,
    ST_ClusterDBSCAN(
        location::geography, 
        eps := 500,      -- 500m radius
        minpoints := 2   -- minimum 2 points per cluster
    ) OVER () AS cluster_id,
    ST_X(location) AS longitude,
    ST_Y(location) AS latitude
FROM restaurants
ORDER BY cluster_id;
```

### Heatmap Data

```sql
-- Generate heatmap data (point density)
WITH heatmap AS (
    SELECT 
        location,
        COUNT(*) OVER (
            ORDER BY location::geometry <-> location::geometry
            ROWS BETWEEN 5 PRECEDING AND 5 FOLLOWING
        ) AS density
    FROM restaurants
)
SELECT 
    ST_X(location) AS longitude,
    ST_Y(location) AS latitude,
    density
FROM heatmap
ORDER BY density DESC;
```

---

## Part 5: Performance Optimization

### Query Optimization

```sql
-- BAD: No spatial index usage
SELECT * FROM restaurants
WHERE ST_Distance(location::geography, 
                  ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography) < 1000;

-- GOOD: Uses spatial index
SELECT * FROM restaurants
WHERE ST_DWithin(location::geography, 
                 ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography, 
                 1000);
```

### Bounding Box Pre-filter

```sql
-- Very fast: Uses bounding box operator &&
SELECT * FROM restaurants
WHERE location && ST_MakeEnvelope(-74.0, 40.7, -73.9, 40.8, 4326)
  AND ST_DWithin(location::geography, 
                 ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography, 
                 1000);
```

### Materialized Views

```sql
-- Pre-calculate expensive queries
CREATE MATERIALIZED VIEW restaurant_clusters AS
SELECT 
    name,
    cuisine,
    location,
    ST_ClusterDBSCAN(location::geography, eps := 500, minpoints := 2) 
        OVER () AS cluster_id
FROM restaurants;

CREATE INDEX idx_restaurant_clusters_location 
ON restaurant_clusters USING GIST (location);

-- Refresh when data changes
REFRESH MATERIALIZED VIEW restaurant_clusters;
```

### Partial Indexes

```sql
-- Index only high-rated restaurants (smaller, faster)
CREATE INDEX idx_restaurants_location_highrated 
ON restaurants USING GIST (location)
WHERE rating >= 4.5;

-- Query uses the partial index
SELECT * FROM restaurants
WHERE rating >= 4.5
  AND ST_DWithin(location::geography, 
                 ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography, 
                 1000);
```

---

## Part 6: Complete Location Service

### Uber-like Ride Matching

```sql
-- Find nearest available drivers
CREATE TABLE drivers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    vehicle_type VARCHAR(50),
    rating DECIMAL(3,2),
    is_available BOOLEAN DEFAULT TRUE,
    location GEOMETRY(POINT, 4326),
    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_drivers_location ON drivers USING GIST (location);

-- Find 3 nearest available drivers
WITH rider_location AS (
    SELECT ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography AS loc
)
SELECT 
    d.name,
    d.vehicle_type,
    d.rating,
    ROUND(ST_Distance(d.location::geography, rl.loc)::numeric, 0) AS distance_m,
    ROUND((ST_Distance(d.location::geography, rl.loc) / 12.0)::numeric, 1) AS eta_minutes
FROM drivers d, rider_location rl
WHERE d.is_available = TRUE
  AND ST_DWithin(d.location::geography, rl.loc, 5000)  -- within 5km
ORDER BY d.location <-> (SELECT loc::geometry FROM rider_location)
LIMIT 3;
```

### Delivery Zone Pricing

```sql
-- Calculate delivery fee based on distance from restaurant
CREATE OR REPLACE FUNCTION calculate_delivery_fee(
    restaurant_id INTEGER,
    delivery_lat NUMERIC,
    delivery_lon NUMERIC
) RETURNS NUMERIC AS $$
DECLARE
    distance_km NUMERIC;
    base_fee NUMERIC := 3.00;
    per_km_fee NUMERIC := 1.50;
BEGIN
    SELECT ST_Distance(
        location::geography,
        ST_SetSRID(ST_MakePoint(delivery_lon, delivery_lat), 4326)::geography
    ) / 1000.0
    INTO distance_km
    FROM restaurants
    WHERE id = restaurant_id;
    
    IF distance_km > 5 THEN
        RETURN NULL;  -- Too far for delivery
    END IF;
    
    RETURN base_fee + (distance_km * per_km_fee);
END;
$$ LANGUAGE plpgsql;

-- Use the function
SELECT 
    id,
    name,
    calculate_delivery_fee(id, 40.7580, -73.9855) AS delivery_fee
FROM restaurants
WHERE calculate_delivery_fee(id, 40.7580, -73.9855) IS NOT NULL
ORDER BY delivery_fee;
```

### Real-time Tracking

```sql
-- Store location history
CREATE TABLE location_history (
    id SERIAL PRIMARY KEY,
    driver_id INTEGER REFERENCES drivers(id),
    location GEOMETRY(POINT, 4326),
    speed_kmh NUMERIC,
    heading NUMERIC,  -- degrees
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_location_history_driver_time 
ON location_history(driver_id, recorded_at DESC);

CREATE INDEX idx_location_history_geom 
ON location_history USING GIST (location);

-- Get driver's path for last hour
SELECT 
    ST_MakeLine(location ORDER BY recorded_at) AS path,
    COUNT(*) AS waypoints,
    AVG(speed_kmh) AS avg_speed
FROM location_history
WHERE driver_id = 1
  AND recorded_at > NOW() - INTERVAL '1 hour'
GROUP BY driver_id;
```

---

## 🎯 Final Project: Build a Restaurant Delivery Service

Implement a complete delivery service with:

1. **Restaurant Management**
   - Store restaurants with locations
   - Define delivery zones (polygons)
   - Calculate delivery fees

2. **Order Matching**
   - Find restaurants that deliver to customer location
   - Show distance and estimated delivery time
   - Filter by cuisine, price, rating

3. **Driver Assignment**
   - Find nearest available driver
   - Calculate optimal route
   - Track driver location

4. **Geofencing**
   - Notify when driver enters delivery zone
   - Alert when driver arrives at restaurant
   - Confirm when reaching customer

### Starter Schema

```sql
-- Complete delivery service schema
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    default_location GEOMETRY(POINT, 4326)
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(id),
    restaurant_id INTEGER REFERENCES restaurants(id),
    driver_id INTEGER REFERENCES drivers(id),
    delivery_location GEOMETRY(POINT, 4326),
    status VARCHAR(20),
    delivery_fee NUMERIC(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    delivered_at TIMESTAMP
);

CREATE TABLE order_tracking (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(id),
    location GEOMETRY(POINT, 4326),
    status VARCHAR(50),
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 💻 Code Examples

Complete implementations available in:
- `python-examples/lesson4/` - Full Python service
- `go-examples/lesson4/` - Full Go service

Both include:
- Complete delivery service API
- Real-time location tracking
- Geofencing implementation
- Route optimization
- Performance benchmarks

---

## 📚 Key Takeaways

1. **Buffers** create zones around geometries
2. **Geofencing** detects entry/exit of areas
3. **Spatial indexes** are critical for performance
4. **ST_DWithin** is faster than ST_Distance with filters
5. **Clustering** groups nearby points
6. **Materialized views** cache expensive queries
7. **Partial indexes** optimize specific query patterns
8. **Geography type** for accurate real-world distances

---

## 🎓 Congratulations!

You've completed the PostgreSQL & PostGIS course! 🎉

You now have the skills to:
- ✅ Design and manage relational databases
- ✅ Write complex SQL queries
- ✅ Work with spatial data
- ✅ Build location-based services
- ✅ Optimize for production

### Next Steps

1. **Build Projects**: Apply what you learned
2. **Explore Advanced Topics**:
   - pgRouting for turn-by-turn directions
   - TimescaleDB for time-series data
   - PostGIS Raster for satellite imagery
3. **Contribute**: Share your knowledge
4. **Keep Learning**: PostgreSQL has much more!

---

## 🔍 Additional Resources

- [PostGIS Special Functions Index](https://postgis.net/docs/reference.html)
- [pgRouting](https://pgrouting.org/) - Routing and network analysis
- [TimescaleDB](https://www.timescale.com/) - Time-series extension
- [Citus](https://www.citusdata.com/) - Distributed PostgreSQL

## 💡 Pro Tips

1. Always use spatial indexes on geometry columns
2. Prefer ST_DWithin over ST_Distance for range queries
3. Use geography type for accurate distances
4. Test with EXPLAIN ANALYZE
5. Use materialized views for complex aggregations
6. Implement connection pooling in production
7. Regular VACUUM and ANALYZE for performance
8. Monitor slow query log

---

Thank you for learning with us! Happy building! 🚀🗺️

