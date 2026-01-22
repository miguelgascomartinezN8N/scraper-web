# Content Scraper API

Esta API permite extraer el contenido de texto relevante de cualquier sitio web, eliminando automáticamente imágenes, estilos CSS, scripts y otros elementos no textuales. Es ideal para alimentar modelos de lenguaje (LLMs) o sistemas de análisis de texto.

## Características

- **Extracción de Texto Limpio**: Elimina `<img>`, `<style>`, `<script>`, `<nav>`, `<footer>`, etc.
- **Procesamiento por Lotes**: Permite enviar múltiples URLs en una sola solicitud.
- **Metadatos**: Devuelve el título de la página, conteo de palabras y tiempos de procesamiento.
- **Fácil Integración**: Compatible con n8n, Make y otros sistemas de automatización.

## Instalación

1. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

2. Ejecutar la API:
   ```bash
   python main.py
   ```

## Uso de la API

### Scrapear URLs

**POST** `/scrape`

Cuerpo de la solicitud:
```json
{
  "urls": ["https://example.com", "https://wikipedia.org"],
  "timeout": 30
}
```

### Verificar Estado

**GET** `/health`

## Estructura del Proyecto

- `main.py`: Punto de entrada de la API FastAPI.
- `web_scraper.py`: Lógica de navegación y obtención de HTML.
- `content_extractor.py`: Lógica de limpieza y extracción de texto con BeautifulSoup.
- `models.py`: Definiciones de esquemas Pydantic.
- `config.py`: Configuración de la aplicación.

## Despliegue con Docker

Para desplegar la API rápidamente usando Docker:

1.  **Construir e iniciar el contenedor**:
    ```bash
    docker-compose up -d --build
    ```

2.  **Verificar logs**:
    ```bash
    docker-compose logs -f
    ```

La API estará disponible en el puerto configurado en el archivo `.env` (por defecto 8000).

## Integración con n8n

Para usar esta API en n8n:
1.  Usa un nodo **HTTP Request**.
2.  Método: `POST`.
3.  URL: `http://tu-servidor:8000/scrape`.
4.  Body: `JSON`.
5.  Parámetros:
    ```json
    {
      "urls": ["{{ $node["Input"].json["url"] }}"],
      "timeout": 30
    }
    ```
