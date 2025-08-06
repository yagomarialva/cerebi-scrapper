import requests
from bs4 import BeautifulSoup
from typing import Dict, List, Optional, Any
from loguru import logger
import re
import time
from urllib.parse import urljoin

class SerebiiScraper:
    def __init__(self):
        self.base_url = "https://www.serebii.net"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def get_pokemon_list(self) -> List[Dict[str, str]]:
        """Get list of all Pokémon from the main page"""
        try:
            # Try different Serebii.net Pokédex pages
            urls_to_try = [
                f"{self.base_url}/pokedex-gs/",  # Gold/Silver Pokédex
                f"{self.base_url}/pokedex-xy/",   # X/Y Pokédex
                f"{self.base_url}/pokedex-sm/",   # Sun/Moon Pokédex
                f"{self.base_url}/pokedex-swsh/", # Sword/Shield Pokédex
                f"{self.base_url}/pokedex-sv/",   # Scarlet/Violet Pokédex
            ]
            
            pokemon_links = []
            
            for base_url in urls_to_try:
                logger.info(f"Trying to get Pokémon list from {base_url}")
                try:
                    response = self.session.get(base_url, timeout=30)
                    response.raise_for_status()
                    
                    soup = BeautifulSoup(response.content, 'html.parser')
                    
                    # Look for Pokémon links in the page
                    links = soup.find_all('a', href=True)
                    
                    for link in links:
                        href = link.get('href', '')
                        # Look for URLs like /pokedex-gs/155.shtml
                        if re.search(r'/pokedex-[a-z]+/\d+\.shtml', href):
                            pokemon_name = link.get_text(strip=True)
                            if pokemon_name and pokemon_name not in [p['name'] for p in pokemon_links]:
                                national_dex = self._extract_dex_number(href)
                                if national_dex:
                                    pokemon_links.append({
                                        'name': pokemon_name,
                                        'url': urljoin(self.base_url, href),
                                        'national_dex': national_dex
                                    })
                    
                    if pokemon_links:
                        logger.info(f"Found {len(pokemon_links)} Pokémon from {base_url}")
                        break
                        
                except Exception as e:
                    logger.warning(f"Failed to get Pokémon from {base_url}: {e}")
                    continue
            
            # If still no Pokémon found, try a different approach
            if not pokemon_links:
                logger.warning("No Pokémon found in Pokédex pages, trying alternative approach...")
                pokemon_links = self._get_pokemon_from_main_page()
            
            logger.info(f"Total Pokémon found: {len(pokemon_links)}")
            return pokemon_links
            
        except Exception as e:
            logger.error(f"Error getting Pokémon list: {e}")
            return []
    
    def _get_pokemon_from_main_page(self) -> List[Dict[str, str]]:
        """Alternative method to get Pokémon from main page"""
        try:
            url = f"{self.base_url}/pokemon"
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            pokemon_links = []
            
            # Look for any links that might contain Pokémon data
            all_links = soup.find_all('a', href=True)
            for link in all_links:
                href = link.get('href', '')
                # Look for various Pokémon URL patterns
                if any(pattern in href for pattern in ['/pokemon/', '/pokedex-', '/pokemon/']):
                    pokemon_name = link.get_text(strip=True)
                    if pokemon_name and pokemon_name not in [p['name'] for p in pokemon_links]:
                        national_dex = self._extract_dex_number(href)
                        if national_dex:
                            pokemon_links.append({
                                'name': pokemon_name,
                                'url': urljoin(self.base_url, href),
                                'national_dex': national_dex
                            })
            
            return pokemon_links
            
        except Exception as e:
            logger.error(f"Error getting Pokémon from main page: {e}")
            return []
    
    def _extract_dex_number(self, url: str) -> Optional[int]:
        """Extract National Dex number from URL"""
        # Look for patterns like /pokedex-gs/155.shtml or /pokemon/155
        match = re.search(r'/(?:pokedex-[a-z]+|pokemon)/(\d+)', url)
        return int(match.group(1)) if match else None
    
    def scrape_pokemon(self, pokemon_url: str) -> Optional[Dict[str, Any]]:
        """Scrape detailed Pokémon data from individual page"""
        try:
            logger.info(f"Scraping Pokémon from {pokemon_url}")
            response = self.session.get(pokemon_url, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            pokemon_data = {
                'url': pokemon_url,
                'name': self._extract_name(soup),
                'national_dex': self._extract_national_dex(soup),
                'types': self._extract_types(soup),
                'abilities': self._extract_abilities(soup),
                'base_stats': self._extract_base_stats(soup),
                'evolution_details': self._extract_evolution_details(soup),
                'moves': self._extract_moves(soup),
                'breeding_info': self._extract_breeding_info(soup),
                'alternate_forms': self._extract_alternate_forms(soup)
            }
            
            # Validate that we got at least basic data
            if pokemon_data['name'] and pokemon_data['national_dex']:
                logger.info(f"Successfully scraped {pokemon_data['name']}")
                return pokemon_data
            else:
                logger.warning(f"Incomplete data for Pokémon from {pokemon_url}")
                return None
            
        except requests.RequestException as e:
            logger.error(f"Network error scraping Pokémon from {pokemon_url}: {e}")
            return None
        except Exception as e:
            logger.error(f"Error scraping Pokémon from {pokemon_url}: {e}")
            return None
    
    def _extract_name(self, soup: BeautifulSoup) -> str:
        """Extract Pokémon name"""
        # Look for the Pokémon name in various places
        title = soup.find('title')
        if title:
            title_text = title.get_text()
            # Extract name from title like "Cyndaquil - #155 - Pokémon"
            name_match = re.search(r'^([^-]+)', title_text)
            if name_match:
                return name_match.group(1).strip()
        
        # Look for name in the page content
        name_elements = soup.find_all(['h1', 'h2', 'h3'], string=re.compile(r'^[A-Z][a-z]+$'))
        for element in name_elements:
            name = element.get_text(strip=True)
            if name and len(name) > 2:  # Avoid short strings
                return name
        
        # Look for name in table headers or specific elements
        name_cells = soup.find_all('td', string=re.compile(r'^[A-Z][a-z]+$'))
        for cell in name_cells:
            name = cell.get_text(strip=True)
            if name and len(name) > 2:
                return name
        
        return "Unknown"
    
    def _extract_national_dex(self, soup: BeautifulSoup) -> Optional[int]:
        """Extract National Dex number"""
        # Try to extract from title first
        title = soup.find('title')
        if title:
            title_text = title.get_text()
            dex_match = re.search(r'#(\d+)', title_text)
            if dex_match:
                return int(dex_match.group(1))
        
        # Try to extract from URL
        url = soup.find('meta', property='og:url')
        if url:
            url_value = url.get('content', '')
            dex_match = re.search(r'/(\d+)\.shtml', url_value)
            if dex_match:
                return int(dex_match.group(1))
        
        # Look for dex number in page content
        content = soup.get_text()
        dex_match = re.search(r'#(\d+)', content)
        if dex_match:
            return int(dex_match.group(1))
        
        return None
    
    def _extract_types(self, soup: BeautifulSoup) -> List[str]:
        """Extract Pokémon types"""
        types = []
        
        # Look for type information in tables
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all('td')
                if len(cells) >= 2:
                    cell_text = cells[0].get_text(strip=True).lower()
                    if 'type' in cell_text:
                        type_value = cells[1].get_text(strip=True)
                        if type_value and type_value not in types:
                            types.append(type_value)
        
        # If no types found in tables, try looking for type images
        type_images = soup.find_all('img', src=re.compile(r'type/.*\.gif'))
        for img in type_images:
            src = img.get('src', '')
            type_match = re.search(r'type/([a-z]+)\.gif', src)
            if type_match:
                type_name = type_match.group(1).title()
                if type_name not in types:
                    types.append(type_name)
        
        # If still no types, try pattern matching in text
        if not types:
            type_pattern = re.compile(r'\b(Grass|Fire|Water|Electric|Ice|Fighting|Poison|Ground|Flying|Psychic|Bug|Rock|Ghost|Dragon|Dark|Steel|Fairy|Normal)\b', re.I)
            all_text = soup.get_text()
            found_types = type_pattern.findall(all_text)
            types = list(set(found_types))
        
        return types
    
    def _extract_abilities(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        """Extract abilities including hidden abilities"""
        abilities = []
        
        # Look for ability information in tables
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all('td')
                if len(cells) >= 2:
                    ability_text = cells[0].get_text(strip=True).lower()
                    if 'ability' in ability_text:
                        ability_name = cells[1].get_text(strip=True)
                        is_hidden = 'hidden' in ability_text
                        abilities.append({
                            'name': ability_name,
                            'hidden': is_hidden
                        })
        
        return abilities
    
    def _extract_base_stats(self, soup: BeautifulSoup) -> Dict[str, int]:
        """Extract base stats"""
        stats = {}
        stat_names = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Defense', 'Speed']
        
        # Look for stats in tables
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all('td')
                if len(cells) >= 2:
                    cell_text = cells[0].get_text(strip=True)
                    if cell_text in stat_names:
                        try:
                            stat_value = int(cells[1].get_text(strip=True))
                            stats[cell_text] = stat_value
                        except ValueError:
                            continue
        
        # If no stats found, try looking for "Base Stats" section
        if not stats:
            content = soup.get_text()
            stats_section = re.search(r'Base Stats.*?Total:\s*(\d+)', content, re.DOTALL)
            if stats_section:
                # Try to extract individual stats from the section
                stat_matches = re.findall(r'(HP|Attack|Defense|Sp\. Atk|Sp\. Defense|Speed)\s*(\d+)', content)
                for stat_name, stat_value in stat_matches:
                    try:
                        stats[stat_name] = int(stat_value)
                    except ValueError:
                        continue
        
        return stats
    
    def _extract_evolution_details(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """Extract evolution information"""
        evolution_info = {
            'pre_evolution': None,
            'evolution_method': None,
            'next_evolutions': []
        }
        
        # Look for evolution information in tables or text
        content = soup.get_text()
        
        # Look for evolution patterns
        evolution_patterns = [
            r'evolves into\s+([A-Za-z]+)',
            r'evolves from\s+([A-Za-z]+)',
            r'evolution.*?([A-Za-z]+)'
        ]
        
        for pattern in evolution_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            if matches:
                evolution_info['next_evolutions'].extend(matches)
        
        return evolution_info
    
    def _extract_moves(self, soup: BeautifulSoup) -> Dict[str, List[str]]:
        """Extract moves by different categories"""
        moves = {
            'level_up': [],
            'tm': [],
            'egg': [],
            'tutor': []
        }
        
        # Look for move tables
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all('td')
                if len(cells) >= 2:
                    move_name = cells[0].get_text(strip=True)
                    move_type = cells[1].get_text(strip=True).lower()
                    
                    if 'level' in move_type or 'learn' in move_type:
                        moves['level_up'].append(move_name)
                    elif 'tm' in move_type:
                        moves['tm'].append(move_name)
                    elif 'egg' in move_type:
                        moves['egg'].append(move_name)
                    elif 'tutor' in move_type:
                        moves['tutor'].append(move_name)
        
        return moves
    
    def _extract_breeding_info(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """Extract breeding information"""
        breeding_info = {
            'egg_groups': [],
            'hatch_cycles': None,
            'gender_ratio': None
        }
        
        # Look for breeding information in tables
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all('td')
                if len(cells) >= 2:
                    cell_text = cells[0].get_text(strip=True).lower()
                    if 'egg group' in cell_text:
                        breeding_info['egg_groups'] = [cells[1].get_text(strip=True)]
                    elif 'hatch' in cell_text:
                        try:
                            breeding_info['hatch_cycles'] = int(cells[1].get_text(strip=True))
                        except ValueError:
                            pass
                    elif 'gender' in cell_text:
                        breeding_info['gender_ratio'] = cells[1].get_text(strip=True)
        
        return breeding_info
    
    def _extract_alternate_forms(self, soup: BeautifulSoup) -> List[str]:
        """Extract alternate forms"""
        forms = []
        
        # Look for form information
        form_links = soup.find_all('a', href=re.compile(r'.*form.*'))
        for link in form_links:
            form_name = link.get_text(strip=True)
            if form_name and form_name not in forms:
                forms.append(form_name)
        
        return forms
    
    def scrape_all_pokemon(self) -> List[Dict[str, Any]]:
        """Scrape all Pokémon data"""
        pokemon_list = self.get_pokemon_list()
        all_pokemon_data = []
        
        if not pokemon_list:
            logger.error("No Pokémon found to scrape!")
            return []
        
        logger.info(f"Starting to scrape {len(pokemon_list)} Pokémon...")
        
        for i, pokemon in enumerate(pokemon_list, 1):
            logger.info(f"Scraping {pokemon['name']} ({i}/{len(pokemon_list)})...")
            pokemon_data = self.scrape_pokemon(pokemon['url'])
            if pokemon_data:
                all_pokemon_data.append(pokemon_data)
            
            # Be respectful with rate limiting
            time.sleep(1)
        
        logger.info(f"Completed scraping. Successfully scraped {len(all_pokemon_data)} out of {len(pokemon_list)} Pokémon")
        return all_pokemon_data
    
    def scrape_specific_pokemon(self, national_dex: int) -> Optional[Dict[str, Any]]:
        """Scrape a specific Pokémon by National Dex number"""
        # Try different Pokédex formats
        urls_to_try = [
            f"{self.base_url}/pokedex-gs/{national_dex}.shtml",
            f"{self.base_url}/pokedex-xy/{national_dex}.shtml",
            f"{self.base_url}/pokedex-sm/{national_dex}.shtml",
            f"{self.base_url}/pokedex-swsh/{national_dex}.shtml",
            f"{self.base_url}/pokedex-sv/{national_dex}.shtml",
        ]
        
        for url in urls_to_try:
            logger.info(f"Trying to scrape Pokémon #{national_dex} from {url}")
            pokemon_data = self.scrape_pokemon(url)
            if pokemon_data:
                return pokemon_data
        
        logger.error(f"Failed to scrape Pokémon #{national_dex} from any URL")
        return None
    
    def test_cyndaquil_scraping(self) -> Optional[Dict[str, Any]]:
        """Test scraping Cyndaquil specifically"""
        logger.info("Testing Cyndaquil scraping...")
        
        # Test the specific Cyndaquil URL
        cyndaquil_url = "https://www.serebii.net/pokedex-gs/155.shtml"
        pokemon_data = self.scrape_pokemon(cyndaquil_url)
        
        if pokemon_data:
            logger.info(f"Successfully scraped Cyndaquil: {pokemon_data}")
            return pokemon_data
        else:
            logger.error("Failed to scrape Cyndaquil")
            return None 