# Pokémon Scraper API

A comprehensive web scraping API for collecting detailed Pokémon data from [Serebii.net](https://www.serebii.net/pokemon). Built with FastAPI, SQLAlchemy, PostgreSQL, and a modern React frontend.

## 🚀 Features

### Backend (FastAPI)
- **Web Scraping**: Automatically scrapes Pokémon data from Serebii.net
- **RESTful API**: Complete CRUD operations for Pokémon data
- **Background Tasks**: Asynchronous scraping with task tracking
- **Database Storage**: PostgreSQL with SQLAlchemy ORM
- **Docker Support**: Complete containerized setup
- **API Documentation**: Auto-generated Swagger UI and ReDoc
- **Testing**: Comprehensive unit tests
- **Logging**: Structured logging with loguru

### Frontend (React)
- **Modern UI**: Beautiful, responsive interface built with React and Tailwind CSS
- **Real-time Updates**: Live scraping task monitoring with React Query
- **Pokemon Browser**: Comprehensive Pokemon database with search and filtering
- **Detailed Views**: In-depth Pokemon information with stats, evolution, and moves
- **Scraping Management**: Easy-to-use interface for managing scraping tasks
- **Type System**: Full TypeScript support for better development experience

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

### Backend
- **FastAPI**: Modern, fast web framework
- **SQLAlchemy**: Database ORM
- **PostgreSQL**: Primary database
- **Redis**: Caching and task queue (optional)
- **Celery**: Background task processing (optional)
- **BeautifulSoup**: HTML parsing
- **Docker**: Containerization
- **Alembic**: Database migrations
- **Pytest**: Testing framework

### Frontend
- **React 18**: Modern React with hooks and functional components
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first CSS framework
- **React Query**: Data fetching and caching
- **React Router**: Client-side routing
- **Axios**: HTTP client
- **Heroicons**: Beautiful SVG icons

## 🚀 Quick Start

### Using Docker Compose (Recommended)

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd pokemon-scraper
   ```

2. **Start the complete application**:
   ```bash
   # Start all services (Backend + Frontend + Database + Redis)
   docker-compose up --build
   
   # Start with Celery workers (optional)
   docker-compose --profile celery up --build
   ```

3. **Access the application**:
   - **Frontend (React App)**: http://localhost:3000
   - **Backend API**: http://localhost:8000
   - **API Documentation**: http://localhost:8000/docs
   - **ReDoc**: http://localhost:8000/redoc

### Manual Setup

#### Backend Setup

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

4. **Start the backend**:
   ```bash
   uvicorn app.main:app --reload
   ```

#### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env file with your API URL
   ```

4. **Start the development server**:
   ```bash
   npm start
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

### Frontend Usage

1. **Browse Pokémon**: Visit http://localhost:3000 to browse the Pokémon database
2. **Search**: Use the search bar to find specific Pokémon by name or number
3. **Filter by Type**: Use type filters to narrow down results
4. **View Details**: Click on any Pokémon card to see detailed information
5. **Manage Scraping**: Go to the Scraping tab to start new scraping tasks

### API Usage

#### Start Scraping All Pokémon

```bash
curl -X POST "http://localhost:8000/api/v1/pokemon/scrape"
```

#### Start Scraping Specific Pokémon

```bash
curl -X POST "http://localhost:8000/api/v1/pokemon/scrape?pokemon_name=Bulbasaur"
```

#### Get Pokémon by Name

```bash
curl "http://localhost:8000/api/v1/pokemon/name/Bulbasaur"
```

#### Get Pokémon with Pagination

```bash
curl "http://localhost:8000/api/v1/pokemon/?skip=0&limit=10&search=Char&type_filter=Fire"
```

#### Check Scraping Task Status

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
pokemon-scraper/
├── app/                      # Backend (FastAPI)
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
├── frontend/                 # Frontend (React)
│   ├── public/
│   ├── src/
│   │   ├── components/      # React components
│   │   │   ├── common/      # Reusable components
│   │   │   ├── layout/      # Layout components
│   │   │   ├── pokemon/     # Pokemon-specific components
│   │   │   └── scraping/    # Scraping interface
│   │   ├── hooks/           # Custom React hooks
│   │   ├── services/        # API services
│   │   ├── types/           # TypeScript types
│   │   ├── utils/           # Utility functions
│   │   ├── App.tsx          # Main app component
│   │   └── index.tsx        # Entry point
│   ├── Dockerfile           # Frontend Docker configuration
│   ├── nginx.conf           # Nginx configuration
│   ├── package.json         # Frontend dependencies
│   └── tailwind.config.js   # Tailwind CSS configuration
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
├── requirements.txt         # Python dependencies
├── Dockerfile               # Backend Docker configuration
├── docker-compose.yml       # Docker services
├── alembic.ini             # Alembic configuration
├── pytest.ini              # Test configuration
└── README.md               # This file
```

## 🔧 Configuration

### Environment Variables

#### Backend
- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string (optional)
- `LOG_LEVEL`: Logging level (default: INFO)

#### Frontend
- `REACT_APP_API_URL`: Backend API URL (default: http://localhost:8000)

### Docker Services

- **frontend**: React application (port 3000)
- **app**: FastAPI application (port 8000)
- **postgres**: PostgreSQL database (port 5432)
- **redis**: Redis cache (port 6379, optional)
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

1. **Environment Variables**: Set proper database credentials and API URLs
2. **CORS**: Configure allowed origins for production
3. **Rate Limiting**: Implement API rate limiting
4. **Monitoring**: Add application monitoring
5. **Backup**: Set up database backups
6. **SSL**: Use HTTPS in production
7. **CDN**: Consider using a CDN for static assets

### Docker Production

```bash
# Build and run with production settings
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up --build
```

## 🔧 Troubleshooting

### Common Issues

1. **Frontend not connecting to API**:
   - Check `REACT_APP_API_URL` environment variable
   - Ensure backend is running on the correct port
   - Verify CORS settings in the backend

2. **Celery Workers Not Starting**: 
   - Make sure Redis is running
   - Use `--profile celery` when starting with docker-compose

3. **No Pokémon Found**:
   - The scraper includes fallback parsing methods
   - Check the logs for detailed error messages
   - Run `python scripts/test_scraper.py` to debug

4. **Database Connection Issues**:
   - Ensure PostgreSQL is running and accessible
   - Check the `DATABASE_URL` environment variable
   - Run `alembic upgrade head` to apply migrations

5. **Frontend Build Issues**:
   - Ensure all dependencies are installed (`npm install`)
   - Check for TypeScript errors
   - Verify Tailwind CSS configuration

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
- [React](https://reactjs.org/) for the frontend framework
- [Tailwind CSS](https://tailwindcss.com/) for the styling framework

## 📞 Support

For questions or issues, please open an issue on GitHub or contact the maintainers.
