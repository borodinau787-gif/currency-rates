import requests
from bs4 import BeautifulSoup

EXCHANGE_URL = "https://bank.gov.ua/ua/markets/exchangerates"

COLUMNS = ["Код цифровий", "Код літерний", "Назва валюти", "Офіційний курс"]
COL_WIDTHS = [14, 14, 42, 16]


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
            # cols: numeric code, letter code, currency name (skip unit), rate
            rows.append([cells[0], cells[1], cells[3], cells[4]])
    return rows


def format_row(values, widths):
    parts = [f" {v:<{w}} " for v, w in zip(values, widths)]
    return "|" + "|".join(parts) + "|"


def print_table(rows):
    separator_len = sum(w + 3 for w in COL_WIDTHS) + 1
    separator = "-" * separator_len

    print(format_row(COLUMNS, COL_WIDTHS))
    print(separator)

    for row in rows:
        print(format_row(row, COL_WIDTHS))


def main():
    try:
        html = fetch_html(EXCHANGE_URL)
        rates = parse_rates(html)
        if rates:
            print_table(rates)
        else:
            print("Таблицю не знайдено або вона порожня.")
    except requests.RequestException as e:
        print(f"Помилка при отриманні даних: {e}")


if __name__ == "__main__":
    main()