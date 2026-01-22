import requests
from typing import Tuple, Optional
import time
import logging
from content_extractor import ContentExtractor
from config import settings

logger = logging.getLogger(__name__)

class WebScraper:
    """Scraper de sitios web para extraer contenido de texto."""
    
    def __init__(self, timeout: int = None, user_agent: str = None):
        self.timeout = timeout or settings.request_timeout
        self.user_agent = user_agent or settings.user_agent
        self.extractor = ContentExtractor()
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': self.user_agent})
    
    def scrape_url(self, url: str) -> Tuple[Optional[str], Optional[str], Optional[str]]:
        """
        Scrapear una URL y extraer su contenido de texto.
        
        Returns:
            Tupla (título, contenido, error)
        """
        try:
            if not url.startswith(('http://', 'https://')):
                url = f"https://{url}"
                
            logger.info(f"Accediendo a: {url}")
            response = self.session.get(
                url,
                timeout=self.timeout,
                allow_redirects=True,
                verify=False
            )
            response.raise_for_status()
            
            html = response.text
            title = self.extractor.extract_title(html)
            content = self.extractor.extract_text(html)
            
            return title, content, None
            
        except Exception as e:
            error_msg = str(e)
            logger.error(f"Error al scrapear {url}: {error_msg}")
            return None, None, error_msg
    
    def close(self):
        self.session.close()
