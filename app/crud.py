from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from typing import List, Optional, Dict, Any
from . import models
from datetime import datetime

class PokemonCRUD:
    @staticmethod
    def create_pokemon(db: Session, pokemon_data: Dict[str, Any]) -> models.Pokemon:
        """Create a new Pokémon record"""
        db_pokemon = models.Pokemon(**pokemon_data)
        db.add(db_pokemon)
        db.commit()
        db.refresh(db_pokemon)
        return db_pokemon
    
    @staticmethod
    def get_pokemon_by_id(db: Session, pokemon_id: int) -> Optional[models.Pokemon]:
        """Get Pokémon by ID"""
        return db.query(models.Pokemon).filter(models.Pokemon.id == pokemon_id).first()
    
    @staticmethod
    def get_pokemon_by_national_dex(db: Session, national_dex: int) -> Optional[models.Pokemon]:
        """Get Pokémon by National Dex number"""
        return db.query(models.Pokemon).filter(models.Pokemon.national_dex == national_dex).first()
    
    @staticmethod
    def get_pokemon_by_name(db: Session, name: str) -> Optional[models.Pokemon]:
        """Get Pokémon by name (case insensitive)"""
        return db.query(models.Pokemon).filter(
            models.Pokemon.name.ilike(f"%{name}%")
        ).first()
    
    @staticmethod
    def get_all_pokemon(
        db: Session, 
        skip: int = 0, 
        limit: int = 100,
        search: Optional[str] = None,
        type_filter: Optional[str] = None
    ) -> List[models.Pokemon]:
        """Get all Pokémon with optional filtering and pagination"""
        query = db.query(models.Pokemon)
        
        if search:
            query = query.filter(
                or_(
                    models.Pokemon.name.ilike(f"%{search}%"),
                    models.Pokemon.national_dex == int(search) if search.isdigit() else False
                )
            )
        
        if type_filter:
            query = query.filter(models.Pokemon.types.contains([type_filter]))
        
        return query.offset(skip).limit(limit).all()
    
    @staticmethod
    def update_pokemon(db: Session, pokemon_id: int, pokemon_data: Dict[str, Any]) -> Optional[models.Pokemon]:
        """Update Pokémon data"""
        db_pokemon = db.query(models.Pokemon).filter(models.Pokemon.id == pokemon_id).first()
        if db_pokemon:
            for key, value in pokemon_data.items():
                setattr(db_pokemon, key, value)
            db.commit()
            db.refresh(db_pokemon)
        return db_pokemon
    
    @staticmethod
    def delete_pokemon(db: Session, pokemon_id: int) -> bool:
        """Delete Pokémon by ID"""
        db_pokemon = db.query(models.Pokemon).filter(models.Pokemon.id == pokemon_id).first()
        if db_pokemon:
            db.delete(db_pokemon)
            db.commit()
            return True
        return False
    
    @staticmethod
    def count_pokemon(db: Session) -> int:
        """Get total count of Pokémon"""
        return db.query(models.Pokemon).count()

class ScrapingTaskCRUD:
    @staticmethod
    def create_task(db: Session, pokemon_name: Optional[str] = None) -> models.ScrapingTask:
        """Create a new scraping task"""
        db_task = models.ScrapingTask(pokemon_name=pokemon_name)
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        return db_task
    
    @staticmethod
    def get_task_by_id(db: Session, task_id: int) -> Optional[models.ScrapingTask]:
        """Get scraping task by ID"""
        return db.query(models.ScrapingTask).filter(models.ScrapingTask.id == task_id).first()
    
    @staticmethod
    def update_task_status(
        db: Session, 
        task_id: int, 
        status: str, 
        error_message: Optional[str] = None
    ) -> Optional[models.ScrapingTask]:
        """Update task status"""
        db_task = db.query(models.ScrapingTask).filter(models.ScrapingTask.id == task_id).first()
        if db_task:
            db_task.status = status
            if status in ["completed", "failed"]:
                db_task.completed_at = datetime.utcnow()
            if error_message:
                db_task.error_message = error_message
            db.commit()
            db.refresh(db_task)
        return db_task
    
    @staticmethod
    def get_recent_tasks(db: Session, limit: int = 10) -> List[models.ScrapingTask]:
        """Get recent scraping tasks"""
        return db.query(models.ScrapingTask).order_by(
            models.ScrapingTask.started_at.desc()
        ).limit(limit).all() 