# Парсинг HTML из строки (без сети) библиотекой BeautifulSoup.
# bs4 -> https://www.crummy.com/software/BeautifulSoup/bs4/doc/
# find_all -> https://www.crummy.com/software/BeautifulSoup/bs4/doc/#find-all
from bs4 import BeautifulSoup

def extract_links(html):
    soup = BeautifulSoup(html, "html.parser")
    return [a["href"] for a in soup.find_all("a") if a.get("href")]
