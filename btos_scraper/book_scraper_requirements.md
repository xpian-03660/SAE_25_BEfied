# 🛒 Book Scraper

A Python web scraper that collects book data from [Books to Scrape](https://books.toscrape.com), a website designed for practicing web scraping.

---

## Features

- Scrapes book details:
  - Title
  - Price
  - Availability
  - Rating (converted to number)
  - Book link
  - Thumbnail image URL
- Downloads thumbnail images locally.
- Saves all scraped data into a CSV file (`books_data.csv`).
- Handles multiple pages (default: 3 pages, configurable).
- Logs actions and errors using the `logging` module.
- Avoids downloading duplicate images.

---

## Setup & Installation

1. **Clone the repository:**

```bash
git clone <your-repo-url>
cd book-scraper
```

2. **Create a virtual environment (optional but recommended):**

```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\activate     # Windows
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

---

## Usage

Run the scraper with Python:

```bash
python book_scraper.py
```

- By default, it scrapes **3 pages** and saves images in `/images` and CSV in `/data_sheet/books_data.csv`.
- You can adjust `num_pages` and `delay` in the `scrape_books()` function.

---

## Folder Structure

```
book-scraper/
│
├─ images/           # Downloaded book thumbnail images
├─ data_sheet/       # CSV file containing scraped data
├─ book_scraper.py   # Main Python script
├─ requirements.txt  # Python dependencies
└─ README.md         # Project documentation
```

---

## Dependencies

- `requests` – for HTTP requests to get HTML content and images
- `beautifulsoup4` – for parsing HTML
- `pandas` – for saving data to CSV
- `lxml` or `html.parser` – for BeautifulSoup parser (built-in or optional)
- `logging`, `os`, `time` – built-in Python modules

---

## Example CSV Output

| Title                          | Price  | Availability | Rating | Link                                   | Thumbnail URL                           | Thumbnail File Name        |
|--------------------------------|--------|-------------|--------|----------------------------------------|----------------------------------------|----------------------------|
| A Light in the Attic           | £51.77 | In stock    | 3      | https://books.toscrape.com/...         | https://books.toscrape.com/...         | images/A_Light_in_the_Attic.jpg |
| Tipping the Velvet             | £53.74 | In stock    | 1      | https://books.toscrape.com/...         | https://books.toscrape.com/...         | images/Tipping_the_Velvet.jpg |

---

## Notes

- Be respectful to the website: do not scrape too many pages at once.
- This project is for **educational purposes only**.
- Thumbnail images will not re-download if already saved.

---

## License

MIT License

