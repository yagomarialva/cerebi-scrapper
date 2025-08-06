from sqlalchemy import Column, Integer, String, Float, Text, Boolean, JSON, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base

class Pokemon(Base):
    __tablename__ = "pokemon"
    
    id = Column(Integer, primary_key=True, index=True)
    national_dex = Column(Integer, unique=True, index=True)
    name = Column(String(100), unique=True, index=True)
    types = Column(JSON)  # List of types
    abilities = Column(JSON)  # List of abilities with hidden flag
    base_stats = Column(JSON)  # Dict with HP, Attack, Defense, etc.
    evolution_details = Column(JSON)  # Evolution chain info
    moves = Column(JSON)  # Dict with different move categories
    breeding_info = Column(JSON)  # Egg groups, hatch cycles, gender ratio
    alternate_forms = Column(JSON)  # List of alternate forms
    url = Column(String(500))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Pokemon(id={self.id}, name='{self.name}', national_dex={self.national_dex})>"

class ScrapingTask(Base):
    __tablename__ = "scraping_tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    pokemon_name = Column(String(100), nullable=True)  # Null for bulk scraping
    status = Column(String(50), default="pending")  # pending, running, completed, failed
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    error_message = Column(Text, nullable=True)
    
    def __repr__(self):
        return f"<ScrapingTask(id={self.id}, pokemon_name='{self.pokemon_name}', status='{self.status}')>" 