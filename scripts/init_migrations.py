#!/usr/bin/env python3
"""
Initialize Alembic migrations for the Pokémon Scraper API
"""

import os
import sys
import subprocess

def run_command(command):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running command '{command}': {e}")
        print(f"Error output: {e.stderr}")
        return None

def init_migrations():
    """Initialize Alembic migrations"""
    print("Initializing Alembic migrations...")
    
    # Check if alembic directory exists
    if not os.path.exists("alembic"):
        print("Creating initial migration...")
        result = run_command("alembic init alembic")
        if result is None:
            print("Failed to initialize Alembic")
            return False
    
    # Create initial migration
    print("Creating initial migration...")
    result = run_command("alembic revision --autogenerate -m 'Initial migration'")
    if result is None:
        print("Failed to create initial migration")
        return False
    
    print("Migration created successfully!")
    return True

def upgrade_database():
    """Upgrade database to latest migration"""
    print("Upgrading database...")
    result = run_command("alembic upgrade head")
    if result is None:
        print("Failed to upgrade database")
        return False
    
    print("Database upgraded successfully!")
    return True

if __name__ == "__main__":
    print("Pokémon Scraper API - Migration Initialization")
    print("=" * 50)
    
    if init_migrations():
        if upgrade_database():
            print("\n✅ Migration setup completed successfully!")
        else:
            print("\n❌ Database upgrade failed!")
            sys.exit(1)
    else:
        print("\n❌ Migration initialization failed!")
        sys.exit(1) 