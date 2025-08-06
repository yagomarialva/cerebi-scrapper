from fastapi import APIRouter, Depends, HTTPException, Query, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

from ..database import get_db
from ..crud import PokemonCRUD, ScrapingTaskCRUD
from ..scraper import SerebiiScraper
from .. import models

router = APIRouter(prefix="/pokemon", tags=["pokemon"])

# Pydantic models for API responses
class PokemonBase(BaseModel):
    national_dex: int
    name: str
    types: List[str]
    abilities: List[dict]
    base_stats: dict
    evolution_details: dict
    moves: dict
    breeding_info: dict
    alternate_forms: List[str]
    url: str

class PokemonResponse(PokemonBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class ScrapingTaskResponse(BaseModel):
    id: int
    pokemon_name: Optional[str] = None
    status: str
    started_at: datetime
    completed_at: Optional[datetime] = None
    error_message: Optional[str] = None
    
    class Config:
        from_attributes = True

class PaginatedPokemonResponse(BaseModel):
    items: List[PokemonResponse]
    total: int
    page: int
    size: int
    pages: int

@router.get("/", response_model=PaginatedPokemonResponse)
async def get_pokemon(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Number of records to return"),
    search: Optional[str] = Query(None, description="Search by name or national dex"),
    type_filter: Optional[str] = Query(None, description="Filter by type"),
    db: Session = Depends(get_db)
):
    """Get all Pokémon with pagination and filtering"""
    pokemon_list = PokemonCRUD.get_all_pokemon(
        db, skip=skip, limit=limit, search=search, type_filter=type_filter
    )
    total = PokemonCRUD.count_pokemon(db)
    
    return PaginatedPokemonResponse(
        items=pokemon_list,
        total=total,
        page=skip // limit + 1,
        size=limit,
        pages=(total + limit - 1) // limit
    )

@router.get("/{pokemon_id}", response_model=PokemonResponse)
async def get_pokemon_by_id(pokemon_id: int, db: Session = Depends(get_db)):
    """Get Pokémon by ID"""
    pokemon = PokemonCRUD.get_pokemon_by_id(db, pokemon_id)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokémon not found")
    return pokemon

@router.get("/dex/{national_dex}", response_model=PokemonResponse)
async def get_pokemon_by_national_dex(national_dex: int, db: Session = Depends(get_db)):
    """Get Pokémon by National Dex number"""
    pokemon = PokemonCRUD.get_pokemon_by_national_dex(db, national_dex)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokémon not found")
    return pokemon

@router.get("/name/{name}", response_model=PokemonResponse)
async def get_pokemon_by_name(name: str, db: Session = Depends(get_db)):
    """Get Pokémon by name (case insensitive)"""
    pokemon = PokemonCRUD.get_pokemon_by_name(db, name)
    if not pokemon:
        raise HTTPException(status_code=404, detail="Pokémon not found")
    return pokemon

@router.post("/scrape", response_model=ScrapingTaskResponse)
async def start_scraping_task(
    pokemon_name: Optional[str] = Query(None, description="Specific Pokémon to scrape (optional)"),
    national_dex: Optional[int] = Query(None, description="National Dex number to scrape (optional)"),
    background_tasks: BackgroundTasks = None,
    db: Session = Depends(get_db)
):
    """Start a scraping task for a specific Pokémon or all Pokémon"""
    # Create scraping task
    task = ScrapingTaskCRUD.create_task(db, pokemon_name)
    
    # Add background task
    if background_tasks:
        if pokemon_name:
            background_tasks.add_task(scrape_single_pokemon, task.id, pokemon_name, db)
        elif national_dex:
            background_tasks.add_task(scrape_pokemon_by_dex, task.id, national_dex, db)
        else:
            background_tasks.add_task(scrape_all_pokemon, task.id, db)
    
    return task

@router.get("/scrape/tasks", response_model=List[ScrapingTaskResponse])
async def get_scraping_tasks(
    limit: int = Query(10, ge=1, le=100, description="Number of recent tasks to return"),
    db: Session = Depends(get_db)
):
    """Get recent scraping tasks"""
    return ScrapingTaskCRUD.get_recent_tasks(db, limit)

@router.get("/scrape/tasks/{task_id}", response_model=ScrapingTaskResponse)
async def get_scraping_task(task_id: int, db: Session = Depends(get_db)):
    """Get specific scraping task by ID"""
    task = ScrapingTaskCRUD.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Scraping task not found")
    return task

@router.delete("/{pokemon_id}")
async def delete_pokemon(pokemon_id: int, db: Session = Depends(get_db)):
    """Delete Pokémon by ID"""
    success = PokemonCRUD.delete_pokemon(db, pokemon_id)
    if not success:
        raise HTTPException(status_code=404, detail="Pokémon not found")
    return {"message": "Pokémon deleted successfully"}

# Background task functions
async def scrape_single_pokemon(task_id: int, pokemon_name: str, db: Session):
    """Background task to scrape a single Pokémon by name"""
    try:
        # Update task status to running
        ScrapingTaskCRUD.update_task_status(db, task_id, "running")
        
        # Initialize scraper
        scraper = SerebiiScraper()
        
        # Get Pokémon list to find the specific Pokémon
        pokemon_list = scraper.get_pokemon_list()
        target_pokemon = None
        
        for pokemon in pokemon_list:
            if pokemon['name'].lower() == pokemon_name.lower():
                target_pokemon = pokemon
                break
        
        if not target_pokemon:
            ScrapingTaskCRUD.update_task_status(
                db, task_id, "failed", f"Pokémon '{pokemon_name}' not found"
            )
            return
        
        # Scrape the Pokémon
        pokemon_data = scraper.scrape_pokemon(target_pokemon['url'])
        
        if pokemon_data:
            # Check if Pokémon already exists
            existing_pokemon = PokemonCRUD.get_pokemon_by_national_dex(
                db, pokemon_data['national_dex']
            )
            
            if existing_pokemon:
                # Update existing Pokémon
                PokemonCRUD.update_pokemon(db, existing_pokemon.id, pokemon_data)
            else:
                # Create new Pokémon
                PokemonCRUD.create_pokemon(db, pokemon_data)
            
            ScrapingTaskCRUD.update_task_status(db, task_id, "completed")
        else:
            ScrapingTaskCRUD.update_task_status(
                db, task_id, "failed", f"Failed to scrape data for '{pokemon_name}'"
            )
    
    except Exception as e:
        ScrapingTaskCRUD.update_task_status(
            db, task_id, "failed", str(e)
        )

async def scrape_pokemon_by_dex(task_id: int, national_dex: int, db: Session):
    """Background task to scrape a specific Pokémon by National Dex number"""
    try:
        # Update task status to running
        ScrapingTaskCRUD.update_task_status(db, task_id, "running")
        
        # Initialize scraper
        scraper = SerebiiScraper()
        
        # Scrape the specific Pokémon
        pokemon_data = scraper.scrape_specific_pokemon(national_dex)
        
        if pokemon_data:
            # Check if Pokémon already exists
            existing_pokemon = PokemonCRUD.get_pokemon_by_national_dex(
                db, pokemon_data['national_dex']
            )
            
            if existing_pokemon:
                # Update existing Pokémon
                PokemonCRUD.update_pokemon(db, existing_pokemon.id, pokemon_data)
            else:
                # Create new Pokémon
                PokemonCRUD.create_pokemon(db, pokemon_data)
            
            ScrapingTaskCRUD.update_task_status(db, task_id, "completed")
        else:
            ScrapingTaskCRUD.update_task_status(
                db, task_id, "failed", f"Failed to scrape data for Pokémon #{national_dex}"
            )
    
    except Exception as e:
        ScrapingTaskCRUD.update_task_status(
            db, task_id, "failed", str(e)
        )

async def scrape_all_pokemon(task_id: int, db: Session):
    """Background task to scrape all Pokémon"""
    try:
        # Update task status to running
        ScrapingTaskCRUD.update_task_status(db, task_id, "running")
        
        # Initialize scraper
        scraper = SerebiiScraper()
        
        # Scrape all Pokémon
        all_pokemon_data = scraper.scrape_all_pokemon()
        
        # Save to database
        for pokemon_data in all_pokemon_data:
            if pokemon_data:
                existing_pokemon = PokemonCRUD.get_pokemon_by_national_dex(
                    db, pokemon_data['national_dex']
                )
                
                if existing_pokemon:
                    # Update existing Pokémon
                    PokemonCRUD.update_pokemon(db, existing_pokemon.id, pokemon_data)
                else:
                    # Create new Pokémon
                    PokemonCRUD.create_pokemon(db, pokemon_data)
        
        ScrapingTaskCRUD.update_task_status(db, task_id, "completed")
    
    except Exception as e:
        ScrapingTaskCRUD.update_task_status(
            db, task_id, "failed", str(e)
        ) 