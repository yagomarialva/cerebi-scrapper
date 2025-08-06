from celery import current_task
from sqlalchemy.orm import Session
from loguru import logger
import time

from .database import SessionLocal
from .scraper import SerebiiScraper
from .crud import PokemonCRUD, ScrapingTaskCRUD

def get_db():
    """Get database session for Celery tasks"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@current_task.task
def scrape_single_pokemon_task(task_id: int, pokemon_name: str):
    """Celery task to scrape a single Pokémon"""
    db = SessionLocal()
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
            logger.info(f"Successfully scraped {pokemon_name}")
        else:
            ScrapingTaskCRUD.update_task_status(
                db, task_id, "failed", f"Failed to scrape data for '{pokemon_name}'"
            )
    
    except Exception as e:
        logger.error(f"Error scraping {pokemon_name}: {e}")
        ScrapingTaskCRUD.update_task_status(
            db, task_id, "failed", str(e)
        )
    finally:
        db.close()

@current_task.task
def scrape_all_pokemon_task(task_id: int):
    """Celery task to scrape all Pokémon"""
    db = SessionLocal()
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
        logger.info(f"Successfully scraped {len(all_pokemon_data)} Pokémon")
    
    except Exception as e:
        logger.error(f"Error scraping all Pokémon: {e}")
        ScrapingTaskCRUD.update_task_status(
            db, task_id, "failed", str(e)
        )
    finally:
        db.close() 