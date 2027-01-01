import json, re
from datetime import datetime, timezone
from urllib.parse import urljoin
from io import BytesIO
import requests
from bs4 import BeautifulSoup
import pdfplumber

BASE = "https://www.lotteryagent.kerala.gov.in/result/public/"
HEADERS = {"User-Agent": "BhagyaKeralamIndependentDisplay/1.0"}

def main():
    response = requests.get(BASE, headers=HEADERS, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    table = next((t for t in soup.find_all("table") if "Lottery/DrawNo" in t.get_text(" ", strip=True)), None)
    if table is None:
        raise RuntimeError("Official results table not found; refusing to guess.")
    chosen = None
    for row in table.find_all("tr")[1:]:
        cells = row.find_all(["td", "th"])
        link = row.find("a", href=True)
        if len(cells) >= 3 and link:
            chosen = (cells[1].get_text(" ", strip=True), cells[2].get_text(" ", strip=True), urljoin(BASE, link["href"]))
            break
    if not chosen:
        raise RuntimeError("No official download link found.")
    draw_name, draw_date, pdf_url = chosen
    if not pdf_url.startswith("https://www.lotteryagent.kerala.gov.in/"):
        raise RuntimeError("Download link is not on official LOTIS host.")
    doc = requests.get(pdf_url, headers=HEADERS, timeout=45)
    doc.raise_for_status()
    if not doc.content.startswith(b"%PDF"):
        raise RuntimeError("Official download did not return a PDF.")
    with pdfplumber.open(BytesIO(doc.content)) as pdf:
        extracted = "\n\n".join(page.extract_text() or "" for page in pdf.pages).strip()
    if len(extracted) < 80:
        raise RuntimeError("PDF text extraction too short; refusing to publish.")
    data = {
        "verified": False,
        "status": "Downloaded from official LOTIS portal. Automated PDF text extraction can contain errors. Verify every number in the linked original PDF.",
        "draw_name": re.sub(r"\\s+", " ", draw_name),
        "draw_date": draw_date,
        "checked_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "source_url": pdf_url,
        "extracted_text": extracted
    }
    with open("results.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("Fetched latest official document:", draw_name, draw_date)

if __name__ == "__main__":
    main()
