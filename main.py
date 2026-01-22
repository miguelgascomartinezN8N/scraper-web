from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import logging
import time
import uuid
from datetime import datetime
from typing import Dict

from models import ScrapeRequest, ScrapeResponse, PageContent, HealthCheck
from web_scraper import WebScraper
from config import settings

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Content Scraper API",
    description="API para extraer contenido de texto relevante de sitios web (sin imágenes ni CSS)",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

results_store: Dict[str, ScrapeResponse] = {}

@app.get("/health", response_model=HealthCheck)
async def health_check():
    return HealthCheck(
        status="healthy",
        version="1.0.0",
        timestamp=datetime.now().isoformat()
    )

@app.post("/scrape", response_model=ScrapeResponse)
async def scrape_content(request: ScrapeRequest):
    request_id = f"req_{uuid.uuid4().hex[:12]}"
    start_time = time.time()
    
    logger.info(f"Iniciando extracción de contenido para {len(request.urls)} URLs (ID: {request_id})")
    
    scraper = WebScraper(timeout=request.timeout)
    results = []
    successful_urls = 0
    
    for url in request.urls:
        url_start = time.time()
        title, content, error = scraper.scrape_url(url)
        
        processing_time = time.time() - url_start
        
        if not error:
            successful_urls += 1
            status = "success"
        else:
            status = "error"
            
        word_count = len(content.split()) if content else 0
        
        results.append(PageContent(
            url=url,
            title=title,
            content=content,
            word_count=word_count,
            status=status,
            error_message=error,
            processing_time=processing_time
        ))
        
    scraper.close()
    
    total_time = time.time() - start_time
    response = ScrapeResponse(
        request_id=request_id,
        status="completed",
        total_urls=len(request.urls),
        successful_urls=successful_urls,
        results=results,
        processing_time=total_time
    )
    
    results_store[request_id] = response
    return response

@app.get("/results/{request_id}", response_model=ScrapeResponse)
async def get_results(request_id: str):
    if request_id not in results_store:
        raise HTTPException(status_code=404, detail="Solicitud no encontrada")
    return results_store[request_id]

@app.get("/")
async def root():
    return {
        "name": "Content Scraper API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "scrape": "/scrape (POST)",
            "results": "/results/{request_id} (GET)"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.api_host, port=settings.api_port)
