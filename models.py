from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime

class ScrapeRequest(BaseModel):
    urls: List[str] = Field(..., description="Lista de URLs a scrapear")
    timeout: int = Field(30, description="Timeout en segundos por solicitud")
    extract_all_text: bool = Field(True, description="Si se debe extraer todo el texto relevante")

class PageContent(BaseModel):
    url: str
    title: Optional[str] = None
    content: Optional[str] = None
    word_count: int = 0
    status: str
    error_message: Optional[str] = None
    processing_time: float

class ScrapeResponse(BaseModel):
    request_id: str
    status: str
    total_urls: int
    successful_urls: int
    results: List[PageContent]
    processing_time: float
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class HealthCheck(BaseModel):
    status: str
    version: str
    timestamp: str
