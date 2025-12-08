-- Initialize database with PostGIS extension
-- This script runs automatically when the database is first created

-- Enable PostGIS extension
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS postgis_topology;

-- Verify PostGIS is installed
SELECT PostGIS_Version();

-- Create a simple test table to verify everything works
CREATE TABLE IF NOT EXISTS setup_test (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO setup_test (name) VALUES ('Database initialized successfully!');

-- Display success message
DO $$
BEGIN
    RAISE NOTICE 'PostGIS database initialized successfully!';
    RAISE NOTICE 'PostGIS version: %', PostGIS_Version();
END $$;

