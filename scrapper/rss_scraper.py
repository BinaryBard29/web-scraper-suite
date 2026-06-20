import feedparser
from tqdm import tqdm


class RSSScraper:

    def scrape(self, url):

        articles = []

        feed = feedparser.parse(url)

        for entry in tqdm(feed.entries, desc="News"):

            articles.append({

                "Title": entry.get("title"),
                "Published": entry.get("published"),
                "Link": entry.get("link"),
                "Summary": entry.get("summary")

            })

        return articles