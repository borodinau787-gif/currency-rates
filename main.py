


import requests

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

if name == "main":
    html = fetch_html(EXCHANGE_URL)
    print(html[:500])