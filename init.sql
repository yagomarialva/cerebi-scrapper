-- Initialize PostgreSQL database for Pokémon Scraper API

-- Create database if it doesn't exist (this is handled by docker-compose)
-- CREATE DATABASE pokemon_db;

-- Connect to the database
\c pokemon_db;

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";

-- Create indexes for better performance
-- These will be created by SQLAlchemy, but we can add custom ones here if needed

-- Grant permissions
GRANT ALL PRIVILEGES ON DATABASE pokemon_db TO pokemon_user;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO pokemon_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO pokemon_user;

-- Set default privileges for future tables
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO pokemon_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO pokemon_user; 