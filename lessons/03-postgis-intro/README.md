# Lesson 3: PostGIS Introduction

Welcome to spatial databases! PostGIS extends PostgreSQL with geographic objects, allowing you to store and query location-based data.

## 📖 What You'll Learn

1. PostGIS fundamentals and geometry types
2. Creating spatial tables
3. Working with Points, LineStrings, and Polygons
4. Spatial queries and relationships
5. Distance calculations
6. Real-world spatial applications

## 🎯 Learning Objectives

By the end of this lesson, you will be able to:
- ✅ Understand spatial data types
- ✅ Create and query geographic data
- ✅ Calculate distances between locations
- ✅ Find points within areas
- ✅ Build location-based applications

---

## Part 1: PostGIS Basics

### What is PostGIS?

PostGIS is a spatial database extension for PostgreSQL that adds support for:
- **Geographic objects** (points, lines, polygons)
- **Spatial functions** (distance, area, intersection)
- **Spatial indexes** (R-tree, GiST)
- **Coordinate systems** (lat/long, projected coordinates)

### Enabling PostGIS

```sql
-- Enable PostGIS extension (already done in docker-compose init)
CREATE EXTENSION IF NOT EXISTS postgis;

-- Check PostGIS version
SELECT PostGIS_Version();

-- Check available spatial reference systems
SELECT srid, auth_name, auth_srid, srtext 
FROM spatial_ref_sys 
WHERE srid IN (4326, 3857) 
LIMIT 5;
```

### Common SRIDs (Spatial Reference System Identifiers)

- **4326** - WGS 84 (GPS coordinates, lat/long)
- **3857** - Web Mercator (Google Maps, OpenStreetMap)
- **2163** - US National Atlas Equal Area

---

## Part 2: Geometry Types

### Point

Represents a single location (x, y coordinates).

```sql
-- Create a point (longitude, latitude)
-- Format: POINT(longitude latitude)
SELECT ST_GeomFromText('POINT(-73.9857 40.7484)', 4326);

-- Using ST_MakePoint (x, y, [z], [m])
SELECT ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326);
```

### LineString

Represents a path or route (sequence of points).

```sql
-- Create a line
SELECT ST_GeomFromText('LINESTRING(-73.9857 40.7484, -73.9851 40.7589)', 4326);
```

### Polygon

Represents an area (closed ring of points).

```sql
-- Create a polygon (first and last points must be the same)
SELECT ST_GeomFromText(
    'POLYGON((
        -73.9857 40.7484,
        -73.9851 40.7589,
        -73.9700 40.7600,
        -73.9700 40.7480,
        -73.9857 40.7484
    ))', 
    4326
);
```

### Multi-geometries

- `MULTIPOINT` - Multiple points
- `MULTILINESTRING` - Multiple lines
- `MULTIPOLYGON` - Multiple polygons

---

## Part 3: Creating Spatial Tables

### Simple Location Table

```sql
CREATE TABLE locations (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    location GEOMETRY(POINT, 4326),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create spatial index for better performance
CREATE INDEX idx_locations_geom ON locations USING GIST (location);
```

### Inserting Spatial Data

```sql
-- Insert locations (famous places in New York)
INSERT INTO locations (name, description, location) VALUES
    ('Times Square', 'Major commercial intersection', 
     ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)),
    
    ('Central Park', 'Large public park', 
     ST_SetSRID(ST_MakePoint(-73.9654, 40.7829), 4326)),
    
    ('Empire State Building', 'Famous skyscraper', 
     ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326)),
    
    ('Statue of Liberty', 'National monument', 
     ST_SetSRID(ST_MakePoint(-74.0445, 40.6892), 4326)),
    
    ('Brooklyn Bridge', 'Historic bridge', 
     ST_SetSRID(ST_MakePoint(-73.9969, 40.7061), 4326));
```

### Restaurant Example

Let's create a more practical example:

```sql
CREATE TABLE restaurants (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    cuisine VARCHAR(100),
    price_range VARCHAR(20),
    rating DECIMAL(3, 2),
    location GEOMETRY(POINT, 4326),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_restaurants_geom ON restaurants USING GIST (location);

-- Insert sample restaurants
INSERT INTO restaurants (name, cuisine, price_range, rating, location) VALUES
    ('Pizza Palace', 'Italian', '$$', 4.5, ST_SetSRID(ST_MakePoint(-73.9851, 40.7580), 4326)),
    ('Sushi Central', 'Japanese', '$$$', 4.8, ST_SetSRID(ST_MakePoint(-73.9857, 40.7490), 4326)),
    ('Burger Joint', 'American', '$', 4.2, ST_SetSRID(ST_MakePoint(-73.9865, 40.7585), 4326)),
    ('Thai Garden', 'Thai', '$$', 4.6, ST_SetSRID(ST_MakePoint(-73.9700, 40.7600), 4326)),
    ('French Bistro', 'French', '$$$$', 4.9, ST_SetSRID(ST_MakePoint(-73.9654, 40.7829), 4326));
```

---

## Part 4: Spatial Queries

### Getting Coordinates

```sql
-- Get latitude and longitude
SELECT 
    name,
    ST_X(location) AS longitude,
    ST_Y(location) AS latitude
FROM locations;

-- Get as GeoJSON
SELECT 
    name,
    ST_AsGeoJSON(location) AS geojson
FROM locations;

-- Get as text
SELECT 
    name,
    ST_AsText(location) AS wkt
FROM locations;
```

### Distance Calculations

```sql
-- Distance in meters (for SRID 4326, uses geography type)
SELECT 
    name,
    ST_Distance(
        location::geography,
        ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography
    ) AS distance_meters
FROM locations
ORDER BY distance_meters;

-- Distance in degrees (less accurate)
SELECT 
    name,
    ST_Distance(
        location,
        ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)
    ) AS distance_degrees
FROM locations
ORDER BY distance_degrees;
```

### Finding Nearby Locations

```sql
-- Find restaurants within 500 meters of Times Square
SELECT 
    name,
    cuisine,
    rating,
    ST_Distance(
        location::geography,
        ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography
    ) AS distance_meters
FROM restaurants
WHERE ST_DWithin(
    location::geography,
    ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
    500  -- 500 meters
)
ORDER BY distance_meters;
```

### Nearest Neighbor Query

```sql
-- Find 3 closest restaurants to a location
SELECT 
    name,
    cuisine,
    ST_Distance(
        location::geography,
        ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326)::geography
    ) AS distance_meters
FROM restaurants
ORDER BY location <-> ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326)
LIMIT 3;
```

---

## Part 5: Spatial Relationships

### Working with Polygons

```sql
-- Create delivery zones table
CREATE TABLE delivery_zones (
    id SERIAL PRIMARY KEY,
    zone_name VARCHAR(100),
    zone_area GEOMETRY(POLYGON, 4326)
);

-- Insert a delivery zone (Times Square area)
INSERT INTO delivery_zones (zone_name, zone_area) VALUES
    ('Midtown Zone', ST_SetSRID(ST_MakePolygon(ST_GeomFromText(
        'LINESTRING(-73.9900 40.7520, -73.9800 40.7520, -73.9800 40.7620, -73.9900 40.7620, -73.9900 40.7520)'
    )), 4326));
```

### Point in Polygon

```sql
-- Find restaurants within delivery zone
SELECT 
    r.name,
    r.cuisine,
    dz.zone_name
FROM restaurants r
INNER JOIN delivery_zones dz ON ST_Within(r.location, dz.zone_area)
ORDER BY r.name;

-- Alternative using ST_Contains
SELECT 
    r.name, 
    r.cuisine
FROM restaurants r, delivery_zones dz
WHERE ST_Contains(dz.zone_area, r.location)
  AND dz.zone_name = 'Midtown Zone';
```

### Buffer (Circle Around Point)

```sql
-- Create 1km buffer around a point
SELECT ST_Buffer(
    ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
    1000  -- 1000 meters
)::geometry;

-- Find restaurants within 1km radius
SELECT 
    name,
    cuisine,
    rating
FROM restaurants
WHERE ST_DWithin(
    location::geography,
    ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
    1000
);
```

---

## Part 6: Practical Examples

### Example 1: Restaurant Finder

```sql
-- Find nearby restaurants with filters
WITH user_location AS (
    SELECT ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography AS loc
)
SELECT 
    r.name,
    r.cuisine,
    r.price_range,
    r.rating,
    ROUND(ST_Distance(r.location::geography, ul.loc)::numeric, 0) AS distance_m
FROM restaurants r, user_location ul
WHERE ST_DWithin(r.location::geography, ul.loc, 2000)  -- 2km radius
  AND r.rating >= 4.5
  AND r.price_range IN ('$', '$$')
ORDER BY distance_m;
```

### Example 2: Bounding Box Query

```sql
-- Find all locations in a rectangular area
SELECT 
    name,
    ST_AsText(location) AS coordinates
FROM locations
WHERE location && ST_MakeEnvelope(-74.0, 40.7, -73.9, 40.8, 4326);
```

### Example 3: Clustering Nearby Points

```sql
-- Group restaurants by proximity using ST_ClusterDBSCAN
SELECT 
    name,
    ST_ClusterDBSCAN(location::geography, eps := 500, minpoints := 2) 
        OVER () AS cluster_id
FROM restaurants
ORDER BY cluster_id;
```

---

## 🎯 Hands-On Exercises

### Exercise 1: Create a City Map

Create tables for:
1. `cities` - Store major cities with points
2. `roads` - Store roads as LineStrings
3. `parks` - Store parks as Polygons

<details>
<summary>💡 Solution</summary>

```sql
CREATE TABLE cities (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200),
    population INTEGER,
    location GEOMETRY(POINT, 4326)
);

CREATE TABLE roads (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200),
    road_type VARCHAR(50),
    path GEOMETRY(LINESTRING, 4326)
);

CREATE TABLE parks (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200),
    area_sqm NUMERIC,
    boundary GEOMETRY(POLYGON, 4326)
);

CREATE INDEX idx_cities_geom ON cities USING GIST (location);
CREATE INDEX idx_roads_geom ON roads USING GIST (path);
CREATE INDEX idx_parks_geom ON parks USING GIST (boundary);
```
</details>

### Exercise 2: Distance Matrix

Calculate distances between all pairs of locations.

<details>
<summary>💡 Solution</summary>

```sql
SELECT 
    l1.name AS from_location,
    l2.name AS to_location,
    ROUND(ST_Distance(
        l1.location::geography,
        l2.location::geography
    )::numeric, 0) AS distance_meters
FROM locations l1
CROSS JOIN locations l2
WHERE l1.id < l2.id
ORDER BY distance_meters;
```
</details>

### Exercise 3: Find Restaurants in Delivery Zone

Find all restaurants that deliver to a specific address.

<details>
<summary>💡 Solution</summary>

```sql
-- Assuming customer at this location
WITH customer AS (
    SELECT ST_SetSRID(ST_MakePoint(-73.9850, 40.7575), 4326) AS location
)
SELECT 
    r.name,
    r.cuisine,
    r.rating,
    ROUND(ST_Distance(r.location::geography, c.location::geography)::numeric, 0) AS distance_m
FROM restaurants r, customer c
WHERE ST_DWithin(r.location::geography, c.location::geography, 3000)  -- 3km delivery radius
ORDER BY r.rating DESC, distance_m;
```
</details>

---

## 💻 Code Examples

Check out complete working examples:
- `python-examples/lesson3/` - Python with PostGIS
- `go-examples/lesson3/` - Go with PostGIS

Both include:
- Creating spatial tables
- Inserting geographic data
- Distance calculations
- Finding nearby locations
- Building a simple restaurant finder

---

## 📚 Key Takeaways

1. **PostGIS** extends PostgreSQL with spatial capabilities
2. **Geometry types**: Point, LineString, Polygon, and Multi-*
3. **SRID 4326** is standard GPS coordinates (lat/long)
4. **Geography type** gives accurate distance in meters
5. **Spatial indexes** (GIST) are essential for performance
6. **ST_DWithin** is efficient for radius searches
7. **ST_Distance** calculates distances between geometries

---

## 🎓 Next Steps

Congratulations! You've completed Lesson 3! 🎉

You now understand:
- ✅ Spatial data types and geometries
- ✅ Distance calculations
- ✅ Spatial queries and relationships
- ✅ Building location-based features

**Ready for advanced spatial features?** Move on to [Lesson 4: Advanced PostGIS](../04-advanced-postgis/README.md) to learn about:
- Complex spatial operations
- Route optimization
- Heatmaps and clustering
- Building a complete location service

---

## 🔍 Additional Resources

- [PostGIS Documentation](https://postgis.net/docs/)
- [PostGIS in Action](https://www.manning.com/books/postgis-in-action-third-edition)
- [Spatial Reference Systems](https://spatialreference.org/)
- [GeoJSON Specification](https://geojson.org/)

## 💡 Pro Tips

1. Always use spatial indexes (GIST) on geometry columns
2. Use geography type for accurate distance calculations
3. SRID 4326 is the most common (GPS coordinates)
4. ST_DWithin is faster than ST_Distance with WHERE
5. Test queries with EXPLAIN ANALYZE
6. Visualize results with tools like QGIS or kepler.gl

Happy mapping! 🗺️

