import os
from datetime import datetime

import pandas as pd
import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from tqdm import tqdm

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


class BookScraper:

    def __init__(self, keyword=None, pages=5):
        self.keyword = keyword.lower() if keyword else None
        self.pages = pages
        self.books = []

        self.session = requests.Session()

        retries = Retry(
            total=5,
            backoff_factor=1,
            status_forcelist=[500, 502, 503, 504],
            allowed_methods=["GET"]
        )

        adapter = HTTPAdapter(max_retries=retries)

        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

    def scrape(self):

        for page in tqdm(range(1, self.pages + 1), desc="Scraping Pages"):

            url = BASE_URL.format(page)

            try:
                response = self.session.get(url, timeout=10)
                response.raise_for_status()
            except Exception as e:
                print(f"Skipping Page {page}: {e}")
                continue

            soup = BeautifulSoup(response.text, "html.parser")

            books = soup.find_all("article", class_="product_pod")

            for book in books:

                title = book.h3.a["title"]

                if self.keyword:
                    if self.keyword not in title.lower():
                        continue

                price = book.find("p", class_="price_color").text

                availability = (
                    book.find("p", class_="instock availability")
                    .text.strip()
                )

                rating = book.find("p")["class"][1]

                link = (
                    "https://books.toscrape.com/catalogue/"
                    + book.h3.a["href"]
                )

                self.books.append({
                    "Title": title,
                    "Price": price,
                    "Availability": availability,
                    "Rating": rating,
                    "Link": link
                })

    def export(self):

        if not self.books:
            print("No books found.")
            return

        os.makedirs("output", exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        df = pd.DataFrame(self.books)

        excel_file = f"output/books_{timestamp}.xlsx"
        csv_file = f"output/books_{timestamp}.csv"

        df.to_excel(excel_file, index=False)
        df.to_csv(csv_file, index=False)

        print(f"\nSaved {len(df)} books")
        print(excel_file)
        print(csv_file)


if __name__ == "__main__":

    keyword = input("Keyword (leave blank for all books): ").strip()

    pages = input("Pages to scrape [default=5]: ").strip()

    pages = int(pages) if pages else 5

    scraper = BookScraper(keyword, pages)

    scraper.scrape()

    scraper.export()