import pytest
from unittest.mock import Mock, patch
from app.scraper import SerebiiScraper
from bs4 import BeautifulSoup

class TestSerebiiScraper:
    
    @pytest.fixture
    def scraper(self):
        return SerebiiScraper()
    
    @pytest.fixture
    def sample_html(self):
        return """
        <html>
            <head><title>Bulbasaur - #001 - Pokémon</title></head>
            <body>
                <table>
                    <tr><td>Type</td><td>Grass</td></tr>
                    <tr><td>Ability</td><td>Overgrow</td></tr>
                    <tr><td>Hidden Ability</td><td>Chlorophyll</td></tr>
                    <tr><td>HP</td><td>45</td></tr>
                    <tr><td>Attack</td><td>49</td></tr>
                    <tr><td>Defense</td><td>49</td></tr>
                </table>
            </body>
        </html>
        """
    
    def test_extract_name(self, scraper, sample_html):
        soup = BeautifulSoup(sample_html, 'html.parser')
        name = scraper._extract_name(soup)
        assert name == "Bulbasaur"
    
    def test_extract_national_dex(self, scraper, sample_html):
        soup = BeautifulSoup(sample_html, 'html.parser')
        dex = scraper._extract_national_dex(soup)
        assert dex == 1
    
    def test_extract_types(self, scraper, sample_html):
        soup = BeautifulSoup(sample_html, 'html.parser')
        types = scraper._extract_types(soup)
        assert "Grass" in types
    
    def test_extract_abilities(self, scraper, sample_html):
        soup = BeautifulSoup(sample_html, 'html.parser')
        abilities = scraper._extract_abilities(soup)
        assert len(abilities) >= 1
        assert any(ability['name'] == 'Overgrow' for ability in abilities)
    
    def test_extract_base_stats(self, scraper, sample_html):
        soup = BeautifulSoup(sample_html, 'html.parser')
        stats = scraper._extract_base_stats(soup)
        assert stats['HP'] == 45
        assert stats['Attack'] == 49
        assert stats['Defense'] == 49
    
    @patch('requests.Session.get')
    def test_get_pokemon_list(self, mock_get, scraper):
        mock_response = Mock()
        mock_response.content = """
        <html>
            <table>
                <tr><td><a href="/pokemon/001">Bulbasaur</a></td></tr>
                <tr><td><a href="/pokemon/002">Ivysaur</a></td></tr>
            </table>
        </html>
        """
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        pokemon_list = scraper.get_pokemon_list()
        assert len(pokemon_list) == 2
        assert pokemon_list[0]['name'] == 'Bulbasaur'
        assert pokemon_list[0]['national_dex'] == 1
    
    @patch('requests.Session.get')
    def test_scrape_pokemon(self, mock_get, scraper, sample_html):
        mock_response = Mock()
        mock_response.content = sample_html
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        pokemon_data = scraper.scrape_pokemon("https://www.serebii.net/pokemon/001")
        
        assert pokemon_data is not None
        assert pokemon_data['name'] == 'Bulbasaur'
        assert pokemon_data['national_dex'] == 1
        assert 'Grass' in pokemon_data['types']
        assert pokemon_data['base_stats']['HP'] == 45 