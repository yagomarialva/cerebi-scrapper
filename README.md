# Pokémon Scraper API

A comprehensive web scraping API for collecting detailed Pokémon data from [Serebii.net](https://www.serebii.net/pokemon). Built with FastAPI, SQLAlchemy, and PostgreSQL.

## 🚀 Features

- **Web Scraping**: Automatically scrapes Pokémon data from Serebii.net
- **RESTful API**: Complete CRUD operations for Pokémon data
- **Background Tasks**: Asynchronous scraping with task tracking
- **Database Storage**: PostgreSQL with SQLAlchemy ORM
- **Docker Support**: Complete containerized setup
- **API Documentation**: Auto-generated Swagger UI and ReDoc
- **Testing**: Comprehensive unit tests
- **Logging**: Structured logging with loguru

## 📊 Data Collected

For each Pokémon, the API collects:

- **Basic Info**: Name, National Dex number, URL
- **Types**: Primary and secondary types
- **Abilities**: Regular and hidden abilities
- **Base Stats**: HP, Attack, Defense, Sp. Atk, Sp. Def, Speed
- **Evolution Details**: Pre-evolution, evolution method, next evolutions
- **Moves**: Learned by level up, TM, egg, tutor
- **Breeding Info**: Egg groups, hatch cycles, gender ratio
- **Alternate Forms**: Different forms of the Pokémon

## 🛠️ Tech Stack

- **FastAPI**: Modern, fast web framework
- **SQLAlchemy**: Database ORM
- **PostgreSQL**: Primary database
- **Redis**: Caching and task queue (optional)
- **Celery**: Background task processing (optional)
- **BeautifulSoup**: HTML parsing
- **Docker**: Containerization
- **Alembic**: Database migrations
- **Pytest**: Testing framework

## 🚀 Quick Start

### Using Docker (Recommended)

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd cerebi-scrapper
   ```

2. **Start the application**:
   ```bash
   # Start basic services (API + Database + Redis)
   docker-compose up --build
   
   # Start with Celery workers (optional)
   docker-compose --profile celery up --build
   ```

3. **Access the API**:
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

### Manual Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up PostgreSQL**:
   ```bash
   # Create database
   createdb pokemon_db
   
   # Set environment variables
   export DATABASE_URL="postgresql://username:password@localhost:5432/pokemon_db"
   ```

3. **Run migrations**:
   ```bash
   alembic upgrade head
   ```

4. **Start the application**:
   ```bash
   uvicorn app.main:app --reload
   ```

### Development Script

Use the provided development script for easy local setup:

```bash
./scripts/start_dev.sh
```

## 📚 API Endpoints

### Pokémon Data

- `GET /api/v1/pokemon/` - Get all Pokémon with pagination
- `GET /api/v1/pokemon/{id}` - Get Pokémon by ID
- `GET /api/v1/pokemon/dex/{national_dex}` - Get Pokémon by National Dex
- `GET /api/v1/pokemon/name/{name}` - Get Pokémon by name
- `DELETE /api/v1/pokemon/{id}` - Delete Pokémon

### Scraping Tasks

- `POST /api/v1/pokemon/scrape` - Start scraping task
- `GET /api/v1/pokemon/scrape/tasks` - Get recent tasks
- `GET /api/v1/pokemon/scrape/tasks/{task_id}` - Get specific task

### System

- `GET /` - API information
- `GET /health` - Health check
- `GET /stats` - API statistics

## 🔧 Usage Examples

### Start Scraping All Pokémon

```bash
curl -X POST "http://localhost:8000/api/v1/pokemon/scrape"
```

### Start Scraping Specific Pokémon

```bash
curl -X POST "http://localhost:8000/api/v1/pokemon/scrape?pokemon_name=Bulbasaur"
```

### Get Pokémon by Name

```bash
curl "http://localhost:8000/api/v1/pokemon/name/Bulbasaur"
```

### Get Pokémon with Pagination

```bash
curl "http://localhost:8000/api/v1/pokemon/?skip=0&limit=10&search=Char&type_filter=Fire"
```

### Check Scraping Task Status

```bash
curl "http://localhost:8000/api/v1/pokemon/scrape/tasks/1"
```

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_scraper.py

# Test the scraper manually
python scripts/test_scraper.py
```

## 📁 Project Structure

```
cerebi-scrapper/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── database.py          # Database configuration
│   ├── models.py            # SQLAlchemy models
│   ├── crud.py              # Database operations
│   ├── scraper.py           # Web scraping logic
│   ├── celery_app.py        # Celery configuration
│   ├── tasks.py             # Background tasks
│   └── routers/
│       ├── __init__.py
│       └── pokemon.py       # API routes
├── tests/
│   ├── __init__.py
│   ├── test_api.py          # API tests
│   └── test_scraper.py      # Scraper tests
├── scripts/
│   ├── start_dev.sh         # Development startup script
│   ├── init_migrations.py   # Migration initialization
│   └── test_scraper.py      # Manual scraper testing
├── alembic/                 # Database migrations
├── logs/                    # Application logs
├── requirements.txt          # Python dependencies
├── Dockerfile               # Docker configuration
├── docker-compose.yml       # Docker services
├── alembic.ini             # Alembic configuration
├── pytest.ini              # Test configuration
└── README.md               # This file
```

## 🔧 Configuration

### Environment Variables

- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string (optional)
- `LOG_LEVEL`: Logging level (default: INFO)

### Docker Services

- **app**: FastAPI application
- **postgres**: PostgreSQL database
- **redis**: Redis cache (optional)
- **celery_worker**: Background task worker (optional, use `--profile celery`)
- **celery_beat**: Scheduled task scheduler (optional, use `--profile celery`)

## 📊 Database Schema

### Pokemon Table
- `id`: Primary key
- `national_dex`: National Pokédex number
- `name`: Pokémon name
- `types`: JSON array of types
- `abilities`: JSON array of abilities
- `base_stats`: JSON object of base stats
- `evolution_details`: JSON object of evolution info
- `moves`: JSON object of moves by category
- `breeding_info`: JSON object of breeding data
- `alternate_forms`: JSON array of alternate forms
- `url`: Source URL
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

### ScrapingTask Table
- `id`: Primary key
- `pokemon_name`: Target Pokémon (null for bulk)
- `status`: Task status (pending/running/completed/failed)
- `started_at`: Task start time
- `completed_at`: Task completion time
- `error_message`: Error details if failed

## 🚀 Deployment

### Production Considerations

1. **Environment Variables**: Set proper database credentials
2. **CORS**: Configure allowed origins
3. **Rate Limiting**: Implement API rate limiting
4. **Monitoring**: Add application monitoring
5. **Backup**: Set up database backups
6. **SSL**: Use HTTPS in production

### Docker Production

```bash
# Build production image
docker build -t pokemon-scraper-api .

# Run with production settings
docker run -d \
  -p 8000:8000 \
  -e DATABASE_URL="postgresql://user:pass@host:5432/db" \
  pokemon-scraper-api
```

## 🔧 Troubleshooting

### Common Issues

1. **Celery Workers Not Starting**: 
   - Make sure Redis is running
   - Use `--profile celery` when starting with docker-compose

2. **No Pokémon Found**:
   - The scraper includes fallback parsing methods
   - Check the logs for detailed error messages
   - Run `python scripts/test_scraper.py` to debug

3. **Database Connection Issues**:
   - Ensure PostgreSQL is running and accessible
   - Check the `DATABASE_URL` environment variable
   - Run `alembic upgrade head` to apply migrations

4. **Health Check Failing**:
   - The health check now uses proper SQLAlchemy text() function
   - Check database connectivity and credentials

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Serebii.net](https://www.serebii.net) for providing Pokémon data
- [FastAPI](https://fastapi.tiangolo.com/) for the excellent web framework
- [SQLAlchemy](https://www.sqlalchemy.org/) for database ORM
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) for HTML parsing

## 📞 Support

For questions or issues, please open an issue on GitHub or contact the maintainers.
