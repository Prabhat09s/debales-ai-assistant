import requests
from bs4 import BeautifulSoup

URLS = [
    "https://debales.ai",
    "https://debales.ai/blog",
    "https://debales.ai/products",
    "https://debales.ai/about",
    "https://debales.ai/contact"
]

def scrape_page(url):
    try:
        res = requests.get(url, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")
        return " ".join([p.get_text(strip=True) for p in soup.find_all("p")])
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return ""

def save_data():
    print("Scraping data...\n")
    data = ""

    for url in URLS:
        print(f"Scraping: {url}")
        data += scrape_page(url) + "\n\n"

    with open("data.txt", "w", encoding="utf-8") as f:
        f.write(data)

    print("\nData saved to data.txt")

if __name__ == "__main__":
    save_data()