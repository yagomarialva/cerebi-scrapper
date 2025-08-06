from celery import Celery
import os

# Create Celery app
celery_app = Celery(
    "pokemon_scraper",
    broker=os.getenv("REDIS_URL", "redis://redis:6379/0"),
    backend=os.getenv("REDIS_URL", "redis://redis:6379/0"),
    include=["app.tasks"]
)

# Celery configuration
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 minutes
    task_soft_time_limit=25 * 60,  # 25 minutes
    worker_prefetch_multiplier=1,
    worker_max_tasks_per_child=1000,
)

# Optional: Configure periodic tasks
celery_app.conf.beat_schedule = {
    # Example: Scrape all Pokémon every day at 2 AM
    # "scrape-all-pokemon": {
    #     "task": "app.tasks.scrape_all_pokemon_task",
    #     "schedule": crontab(hour=2, minute=0),
    # },
} 