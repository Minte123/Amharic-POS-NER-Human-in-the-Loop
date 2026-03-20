import requests
from bs4 import BeautifulSoup
import pandas as pd

BBC_URL = "https://www.bbc.com/amharic"

def scrape_articles(limit=5):
    response = requests.get(BBC_URL)
    soup = BeautifulSoup(response.text, "html.parser")

    links = soup.find_all("a", href=True)
    article_urls = []

    for link in links:
        href = link["href"]
        if "/amharic/articles/" in href:
            article_urls.append("https://www.bbc.com" + href)

    article_urls = list(set(article_urls))[:limit]

    articles = []

    for url in article_urls:
        page = requests.get(url)
        soup = BeautifulSoup(page.text, "html.parser")
        paragraphs = soup.find_all("p")
        text = " ".join([p.text for p in paragraphs])
        articles.append(text)

    return pd.DataFrame({"text": articles})