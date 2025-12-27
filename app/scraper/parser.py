from bs4 import Tag
from urllib.parse import urljoin

def parse_sections(soup, base_url):
    sections = []
    tags = soup.find_all(["section", "main", "article"]) or [soup.body]

    for i, tag in enumerate(tags):
        if not isinstance(tag, Tag):
            continue

        text = tag.get_text(" ", strip=True)
        if not text:
            continue

        headings = [h.get_text(strip=True) for h in tag.find_all(["h1","h2","h3"])]
        links = [{"text": a.get_text(strip=True), "href": urljoin(base_url, a["href"])}
                 for a in tag.find_all("a", href=True)]
        images = [{"src": urljoin(base_url, img["src"]), "alt": img.get("alt","")}
                  for img in tag.find_all("img", src=True)]

        html = str(tag)
        sections.append({
            "id": f"section-{i}",
            "type": "section",
            "label": headings[0] if headings else " ".join(text.split()[:6]),
            "sourceUrl": base_url,
            "content": {
                "headings": headings,
                "text": text[:1500],
                "links": links,
                "images": images,
                "lists": [],
                "tables": []
            },
            "rawHtml": html[:1000],
            "truncated": len(html) > 1000
        })

    return sections
