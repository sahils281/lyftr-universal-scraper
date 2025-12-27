from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
from app.scraper.parser import parse_sections

async def js_scrape(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(url, wait_until="networkidle")

        clicks = []
        for btn in await page.query_selector_all("button"):
            txt = await btn.inner_text()
            if "more" in txt.lower():
                await btn.click()
                clicks.append(txt)

        for _ in range(3):
            await page.mouse.wheel(0, 2000)
            await page.wait_for_timeout(1000)

        html = await page.content()
        await browser.close()

    soup = BeautifulSoup(html, "lxml")
    sections = parse_sections(soup, url)

    return {
        "url": url,
        "meta": {"title": "", "description": "", "language": "", "canonical": None},
        "sections": sections,
        "interactions": {"clicks": clicks, "scrolls": 3, "pages": [url]},
        "errors": []
    }
