#!/bin/bash

# Pokémon Scraper API - Development Startup Script

echo "🚀 Starting Pokémon Scraper API in development mode..."
echo "=================================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create logs directory
echo "📁 Creating logs directory..."
mkdir -p logs

# Check if PostgreSQL is running
echo "🗄️  Checking PostgreSQL connection..."
if ! pg_isready -h localhost -p 5432 > /dev/null 2>&1; then
    echo "⚠️  PostgreSQL is not running. Please start PostgreSQL first."
    echo "   You can use Docker: docker run --name postgres -e POSTGRES_PASSWORD=password -p 5432:5432 -d postgres:15"
    exit 1
fi

# Set environment variables
export DATABASE_URL="postgresql://pokemon_user:pokemon_password@localhost:5432/pokemon_db"

# Run database migrations
echo "🔄 Running database migrations..."
alembic upgrade head

# Start the application
echo "🌟 Starting FastAPI application..."
echo "   API: http://localhost:8000"
echo "   Docs: http://localhost:8000/docs"
echo "   ReDoc: http://localhost:8000/redoc"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 