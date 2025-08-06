import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import get_db, Base
from app.models import Pokemon, ScrapingTask

# Create in-memory SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables
Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

class TestPokemonAPI:
    
    def setup_method(self):
        """Setup test database"""
        Base.metadata.create_all(bind=engine)
    
    def teardown_method(self):
        """Cleanup test database"""
        Base.metadata.drop_all(bind=engine)
    
    def test_root_endpoint(self):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "Pokémon Scraper API"
        assert data["version"] == "1.0.0"
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["database"] == "connected"
    
    def test_get_stats(self):
        """Test stats endpoint"""
        response = client.get("/stats")
        assert response.status_code == 200
        data = response.json()
        assert "total_pokemon" in data
        assert "recent_scraping_tasks" in data
        assert "api_version" in data
    
    def test_get_pokemon_empty(self):
        """Test getting Pokémon when database is empty"""
        response = client.get("/api/v1/pokemon/")
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 0
        assert len(data["items"]) == 0
    
    def test_get_pokemon_by_id_not_found(self):
        """Test getting Pokémon by ID when not found"""
        response = client.get("/api/v1/pokemon/999")
        assert response.status_code == 404
        assert response.json()["detail"] == "Pokémon not found"
    
    def test_get_pokemon_by_national_dex_not_found(self):
        """Test getting Pokémon by National Dex when not found"""
        response = client.get("/api/v1/pokemon/dex/999")
        assert response.status_code == 404
        assert response.json()["detail"] == "Pokémon not found"
    
    def test_get_pokemon_by_name_not_found(self):
        """Test getting Pokémon by name when not found"""
        response = client.get("/api/v1/pokemon/name/nonexistent")
        assert response.status_code == 404
        assert response.json()["detail"] == "Pokémon not found"
    
    def test_delete_pokemon_not_found(self):
        """Test deleting Pokémon when not found"""
        response = client.delete("/api/v1/pokemon/999")
        assert response.status_code == 404
        assert response.json()["detail"] == "Pokémon not found"
    
    def test_get_scraping_tasks(self):
        """Test getting scraping tasks"""
        response = client.get("/api/v1/pokemon/scrape/tasks")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_get_scraping_task_not_found(self):
        """Test getting specific scraping task when not found"""
        response = client.get("/api/v1/pokemon/scrape/tasks/999")
        assert response.status_code == 404
        assert response.json()["detail"] == "Scraping task not found"
    
    def test_start_scraping_task(self):
        """Test starting a scraping task"""
        response = client.post("/api/v1/pokemon/scrape")
        assert response.status_code == 200
        data = response.json()
        assert "id" in data
        assert data["status"] == "pending"
        assert data["pokemon_name"] is None
    
    def test_start_scraping_task_specific_pokemon(self):
        """Test starting a scraping task for specific Pokémon"""
        response = client.post("/api/v1/pokemon/scrape?pokemon_name=Bulbasaur")
        assert response.status_code == 200
        data = response.json()
        assert "id" in data
        assert data["status"] == "pending"
        assert data["pokemon_name"] == "Bulbasaur"
    
    def test_pagination_parameters(self):
        """Test pagination parameters"""
        response = client.get("/api/v1/pokemon/?skip=0&limit=10")
        assert response.status_code == 200
        data = response.json()
        assert data["size"] == 10
        assert data["page"] == 1
    
    def test_search_parameter(self):
        """Test search parameter"""
        response = client.get("/api/v1/pokemon/?search=test")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
    
    def test_type_filter_parameter(self):
        """Test type filter parameter"""
        response = client.get("/api/v1/pokemon/?type_filter=Fire")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data 