import asyncio
import httpx
import json
import time
import subprocess
import os

async def test_api():
    # Iniciar el servidor en segundo plano
    process = subprocess.Popen(["python3", "main.py"], cwd="/home/ubuntu/content-scraper-api")
    time.sleep(3)  # Esperar a que el servidor inicie
    
    try:
        async with httpx.AsyncClient() as client:
            # Probar endpoint de salud
            health = await client.get("http://localhost:8000/health")
            print(f"Health Check: {health.status_code}")
            
            # Probar scraping
            payload = {
                "urls": ["https://www.wikipedia.org"],
                "timeout": 10
            }
            print("Enviando solicitud de scraping...")
            response = await client.post("http://localhost:8000/scrape", json=payload, timeout=20)
            
            if response.status_code == 200:
                data = response.json()
                print(f"Scraping exitoso! URLs procesadas: {data['total_urls']}")
                for result in data['results']:
                    print(f"URL: {result['url']}")
                    print(f"Título: {result['title']}")
                    print(f"Palabras: {result['word_count']}")
                    print(f"Contenido (primeros 200 caracteres): {result['content'][:200]}...")
            else:
                print(f"Error en scraping: {response.status_code}")
                print(response.text)
                
    finally:
        process.terminate()

if __name__ == "__main__":
    asyncio.run(test_api())
