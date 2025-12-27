from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from datetime import datetime, timezone
from app.scraper.static import static_scrape
from app.scraper.js import js_scrape

app = FastAPI()

class ScrapeRequest(BaseModel):
    url: HttpUrl

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.post("/scrape")
async def scrape(req: ScrapeRequest):
    try:
        result, sufficient = static_scrape(str(req.url))
        if not sufficient:
            result = await js_scrape(str(req.url))

        result["scrapedAt"] = datetime.now(timezone.utc).isoformat()
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
