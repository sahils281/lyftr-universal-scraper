import requests
from bs4 import BeautifulSoup
from app.scraper.parser import parse_sections

def static_scrape(url):
    res = requests.get(url, timeout=10)
    soup = BeautifulSoup(res.text, "lxml")

    meta = {
        "title": soup.title.string if soup.title else "",
        "description": "",
        "language": soup.html.get("lang") if soup.html else "",
        "canonical": None
    }

    desc = soup.find("meta", attrs={"name": "description"})
    if desc:
        meta["description"] = desc.get("content", "")

    sections = parse_sections(soup, url)
    sufficient = any(len(s["content"]["text"]) > 200 for s in sections)

    return {
        "url": url,
        "meta": meta,
        "sections": sections,
        "interactions": {"clicks": [], "scrolls": 0, "pages": [url]},
        "errors": []
    }, sufficient
