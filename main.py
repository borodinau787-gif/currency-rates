import requests
from bs4 import BeautifulSoup

EXCHANGE_URL = "https://bank.gov.ua/ua/markets/exchangerates"

def fetch_html(url):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (X11; Linux x86_64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/123.0.0.0 Safari/537.36"
        )
    }
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    return response.text

def parse_rates(html):
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("table")
    if table is None:
        return []

    rows = []
    for tr in table.find_all("tr")[1:]:
        cells = [td.get_text(strip=True) for td in tr.find_all("td")]
        if len(cells) >= 5:
            rows.append([cells[0], cells[1], cells[3], cells[4]])
    return rows

if name == "main":
    html = fetch_html(EXCHANGE_URL)
    rates = parse_rates(html)
    print(rates[:3])  # перевіряємо що парсинг працює