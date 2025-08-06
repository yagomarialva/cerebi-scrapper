#!/bin/bash

# Pokemon Scraper - Complete Application Startup Script
# This script starts both the backend and frontend using Docker Compose

set -e

echo "🐾 Starting Pokemon Scraper Application..."
echo "This will start the backend API, frontend React app, database, and Redis"
echo ""

# Check if Docker and Docker Compose are installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Function to handle cleanup on script exit
cleanup() {
    echo ""
    echo "🛑 Stopping services..."
    docker-compose down
    exit 0
}

# Set up signal handlers
trap cleanup SIGINT SIGTERM

# Build and start all services
echo "🚀 Building and starting all services..."
docker-compose up --build

# This line should not be reached unless docker-compose exits
echo ""
echo "✅ Application has stopped."