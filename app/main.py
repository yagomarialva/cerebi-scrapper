from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text
from loguru import logger
import os

from .database import engine, get_db
from .models import Base
from .routers import pokemon

# Create database tables
Base.metadata.create_all(bind=engine)

# Configure logging
logger.add("logs/app.log", rotation="1 day", retention="30 days", level="INFO")

# Create FastAPI app
app = FastAPI(
    title="Pokémon Scraper API",
    description="A comprehensive API for scraping and managing Pokémon data from Serebii.net",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(pokemon.router, prefix="/api/v1")

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Pokémon Scraper API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """Health check endpoint"""
    try:
        # Test database connection using proper text() function
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": "2024-01-01T00:00:00Z"
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }

@app.get("/stats")
async def get_stats(db: Session = Depends(get_db)):
    """Get API statistics"""
    from .crud import PokemonCRUD, ScrapingTaskCRUD
    
    pokemon_count = PokemonCRUD.count_pokemon(db)
    recent_tasks = ScrapingTaskCRUD.get_recent_tasks(db, limit=5)
    
    return {
        "total_pokemon": pokemon_count,
        "recent_scraping_tasks": len(recent_tasks),
        "api_version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 