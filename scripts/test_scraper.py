#!/usr/bin/env python3
"""
Test script to debug the Pokémon scraper
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.scraper import SerebiiScraper
from loguru import logger

def test_scraper():
    """Test the scraper functionality"""
    logger.info("Testing Pokémon Scraper...")
    
    scraper = SerebiiScraper()
    
    # Test Cyndaquil specifically first
    logger.info("Testing Cyndaquil scraping specifically...")
    cyndaquil_data = scraper.test_cyndaquil_scraping()
    
    if cyndaquil_data:
        logger.info("✅ Successfully scraped Cyndaquil!")
        logger.info(f"  Name: {cyndaquil_data['name']}")
        logger.info(f"  National Dex: {cyndaquil_data['national_dex']}")
        logger.info(f"  Types: {cyndaquil_data['types']}")
        logger.info(f"  Base Stats: {cyndaquil_data['base_stats']}")
        logger.info(f"  Abilities: {cyndaquil_data['abilities']}")
    else:
        logger.error("❌ Failed to scrape Cyndaquil")
    
    # Test getting Pokémon list
    logger.info("\nTesting get_pokemon_list()...")
    pokemon_list = scraper.get_pokemon_list()
    
    if pokemon_list:
        logger.info(f"Found {len(pokemon_list)} Pokémon")
        for i, pokemon in enumerate(pokemon_list[:5]):  # Show first 5
            logger.info(f"  {i+1}. {pokemon['name']} (#{pokemon['national_dex']}) - {pokemon['url']}")
        
        # Test scraping first Pokémon
        if pokemon_list:
            first_pokemon = pokemon_list[0]
            logger.info(f"\nTesting scrape_pokemon() for {first_pokemon['name']}...")
            
            pokemon_data = scraper.scrape_pokemon(first_pokemon['url'])
            
            if pokemon_data:
                logger.info(f"Successfully scraped {pokemon_data['name']}")
                logger.info(f"  Types: {pokemon_data['types']}")
                logger.info(f"  Base Stats: {pokemon_data['base_stats']}")
            else:
                logger.error("Failed to scrape Pokémon data")
    else:
        logger.error("No Pokémon found!")
        
        # Try to debug the page structure
        logger.info("Attempting to debug page structure...")
        try:
            import requests
            from bs4 import BeautifulSoup
            
            url = "https://www.serebii.net/pokemon"
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Check page title
            title = soup.find('title')
            logger.info(f"Page title: {title.get_text() if title else 'No title'}")
            
            # Check for tables
            tables = soup.find_all('table')
            logger.info(f"Found {len(tables)} tables")
            
            # Check for links
            links = soup.find_all('a', href=True)
            pokemon_links = [link for link in links if '/pokemon/' in link.get('href', '')]
            logger.info(f"Found {len(pokemon_links)} Pokémon links")
            
            # Show first few links
            for i, link in enumerate(pokemon_links[:10]):
                logger.info(f"  Link {i+1}: {link.get_text(strip=True)} -> {link.get('href')}")
                
        except Exception as e:
            logger.error(f"Error debugging page: {e}")

def test_specific_pokemon():
    """Test scraping a specific Pokémon by National Dex"""
    logger.info("Testing specific Pokémon scraping...")
    
    scraper = SerebiiScraper()
    
    # Test Cyndaquil (National Dex #155)
    logger.info("Testing Cyndaquil (National Dex #155)...")
    cyndaquil_data = scraper.scrape_specific_pokemon(155)
    
    if cyndaquil_data:
        logger.info("✅ Successfully scraped Cyndaquil by National Dex!")
        logger.info(f"  Name: {cyndaquil_data['name']}")
        logger.info(f"  National Dex: {cyndaquil_data['national_dex']}")
        logger.info(f"  Types: {cyndaquil_data['types']}")
        logger.info(f"  Base Stats: {cyndaquil_data['base_stats']}")
    else:
        logger.error("❌ Failed to scrape Cyndaquil by National Dex")

if __name__ == "__main__":
    print("Pokémon Scraper Test")
    print("=" * 50)
    
    # Test Cyndaquil specifically
    test_specific_pokemon()
    
    print("\n" + "=" * 50)
    
    # Test general scraper functionality
    test_scraper() 