from bs4 import BeautifulSoup
import re
import logging

logger = logging.getLogger(__name__)

class ContentExtractor:
    """Clase para extraer contenido de texto relevante de HTML, eliminando ruido."""
    
    def __init__(self):
        # Etiquetas que generalmente contienen contenido no deseado o que no es texto puro
        self.ignored_tags = [
            'script', 'style', 'noscript', 'header', 'footer', 'nav', 
            'aside', 'iframe', 'svg', 'img', 'video', 'audio', 'canvas',
            'button', 'input', 'select', 'textarea', 'form'
        ]

    def extract_text(self, html_content: str) -> str:
        """
        Extrae el texto relevante del HTML eliminando etiquetas innecesarias.
        """
        if not html_content:
            return ""
            
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Eliminar etiquetas ignoradas
        for tag in soup(self.ignored_tags):
            tag.decompose()
            
        # Obtener el texto
        text = soup.get_text(separator='\n')
        
        # Limpiar el texto
        lines = (line.strip() for line in text.splitlines())
        # Romper multi-espacios en una sola línea
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        # Eliminar líneas vacías
        text = '\n'.join(chunk for chunk in chunks if chunk)
        
        return text

    def extract_title(self, html_content: str) -> str:
        """Extrae el título de la página."""
        if not html_content:
            return ""
        soup = BeautifulSoup(html_content, 'html.parser')
        if soup.title:
            return soup.title.string.strip() if soup.title.string else ""
        return ""
