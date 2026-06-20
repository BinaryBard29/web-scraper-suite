# 📚 Web Scraper Suite

A modular Python application that scrapes structured data from multiple public sources using BeautifulSoup, Requests, and public APIs.

## Features

- Scrape books from BooksToScrape
- Scrape quotes from QuotesToScrape
- GitHub Repository Search
- Wikipedia Table Extraction
- RSS Feed Scraper
- Keyword Search
- Multiple Page Scraping
- Automatic Retry
- Logging
- Progress Bar
- Export to Excel
- Export to CSV
- Duplicate Removal
- Command Line Interface

---

## Tech Stack

- Python
- BeautifulSoup4
- Requests
- Pandas
- OpenPyXL
- tqdm

---

## Installation

```bash
git clone https://github.com/yourusername/web-scraper-suite.git

cd web-scraper-suite

pip install -r requirements.txt
```

---

## Usage

Books

```bash
python scraper.py --source books --keyword travel --pages 10
```

Quotes

```bash
python scraper.py --source quotes --keyword life --pages 5
```

GitHub

```bash
python scraper.py --source github --keyword python
```

RSS

```bash
python scraper.py --source rss --url https://feeds.bbci.co.uk/news/rss.xml
```

Wikipedia

```bash
python scraper.py --source wiki --url "https://en.wikipedia.org/wiki/List_of_countries_by_population_(United_Nations)"
```

---

## Project Structure

```text
web-scraper-suite/
```

---

## Future Improvements

- SQLite Support
- GUI
- Docker
- Async Scraping
- Scheduler
- Email Notifications

---

## License

MIT
