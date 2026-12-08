import requests
from exel import save_to_excel
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

BASEURL = "https://nasional.kompas.com/"
# BASEURL = "https://kompas.com/"

session = requests.Session()

headers = {
    "User-Agent": "Mozilla/5.0"
}

MAX_ARTICLES = 200
BATCH_SIZE = 30
batch = []
current_url = BASEURL
article_id = 0

while current_url and article_id < MAX_ARTICLES:
    response = session.get(
        current_url,
        headers=headers,
        timeout=15
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")
    news = soup.select(".articleItem")

    for item in news:
        if article_id >= MAX_ARTICLES:
            break
        judul_tag = item.select_one("h2.articleTitle")
        tanggal_tag = item.select_one(".articlePost-date")
        kategori_tag = item.select_one(".articlePost-subtitle")
        link_tag = item.select_one(".article-link")
        if judul_tag and tanggal_tag and kategori_tag and link_tag:
            article_id += 1
            batch.append({
                "id": article_id,
                "judul": judul_tag.get_text(strip=True),
                "tanggal": tanggal_tag.get_text(strip=True),
                "kategori": kategori_tag.get_text(strip=True),
                "link": link_tag["href"]
            })

        if len(batch) >= BATCH_SIZE:
            print(f" \033[33m[INFO]\033[0m Batch akan disimpan ke Excel. Total artikel: {article_id}\n")
            save_to_excel(batch)
            batch.clear()

    next_page = soup.select_one('.paging a[rel~="next"]')
    if next_page:
        current_url = urljoin(
            current_url,
            next_page["href"])
        time.sleep(1)
    else:
        current_url = None

if batch:
    save_to_excel(batch)
    batch.clear()

print(f" \033[32m[SUCCES]\033[0m Scraping selesai. Total artikel: {article_id}\n")

    
