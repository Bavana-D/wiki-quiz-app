import requests
from bs4 import BeautifulSoup

def scrape_wikipedia(url: str):
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("Invalid Wikipedia URL")

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("h1").text
    paragraphs = soup.find_all("p")

    content = " ".join(p.text for p in paragraphs[:10])

    return {
        "title": title,
        "content": content
    }
