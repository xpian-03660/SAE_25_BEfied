# ----------------------------------------------------------
# 🛒 Book Scraper: https://books.toscrape.com
# ----------------------------------------------------------
# This Python script scrapes data about books from an online
# bookstore designed for scraping practice.
#
# It extracts book details like title, price, rating, and 
# availability, downloads their thumbnail images, and saves 
# all data in a CSV file for analysis.
# ----------------------------------------------------------

# 📦 Import libraries (pre-installed with Python or install using pip)
import requests                   # To make HTTP requests to get HTML or images
from bs4 import BeautifulSoup     # To parse and navigate HTML
import pandas as pd               # For creating data tables and saving them
import os                         # For creating folders, saving files
import time                       # To add delays between requests
import logging                    # To show messages in the terminal during script execution

# ----------------------------------------------------------
# 📍 SETUP SECTION
# ----------------------------------------------------------

# Set up logging for better visibility of what's happening
# INFO messages are general status updates, ERROR/WARNING for problems
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

# Constants (unchanging values used throughout the program)
BASE_URL = 'https://books.toscrape.com/catalogue/page-{}.html'  # Format string for pagination
BOOK_BASE_URL = 'https://books.toscrape.com/catalogue/'         # Used to create full book URLs
THUMBNAIL_PREFIX = 'https://books.toscrape.com/'                # Prefix to complete image URL

# Create folders if they don't exist
os.makedirs('data_sheet', exist_ok=True)  # To save final CSV file
os.makedirs('images', exist_ok=True)      # To save downloaded images

# Create an empty list to store all book data
books = []

# ----------------------------------------------------------
# 🔧 HELPER FUNCTIONS (Reusable logic blocks)
# ----------------------------------------------------------

def convert_rating_to_number(rating_text):
    """
    Convert star rating text to a number.
    Example: 'Three' => 3
    """
    rating_dict = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
    return rating_dict.get(rating_text, 0)  # Returns 0 if rating_text is not found

def sanitize_filename(name):
    """
    Remove or replace special characters in filenames that could cause issues.
    For example: "Book: Title!" becomes "Book__Title_"
    """
    return "".join(c if c.isalnum() else "_" for c in name)

def save_thumbnail_image(url, title):
    """
    Downloads and saves the thumbnail image of a book using its title as the filename.
    Avoids re-downloading if the image already exists.
    
    Parameters:
        url (str): Full image URL
        title (str): Book title (used for naming the file)
    
    Returns:
        str: File path where the image is saved or 'Download Failed' if failed
    """
    sanitized_title = sanitize_filename(title)  # Clean up title to make it filename-safe
    image_path = os.path.join('images', f"{sanitized_title}.jpg")  # Full image path

    # Check if image already exists; if so, don't download again
    if os.path.exists(image_path):
        return image_path

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Will raise an HTTPError if something went wrong
        with open(image_path, 'wb') as file:
            file.write(response.content)  # Write the image as binary
        return image_path
    except Exception as e:
        logging.warning(f"Failed to download image for {title}: {e}")
        return "Download Failed"

def extract_book_data(book):
    """
    Extracts the relevant information from a single book <article> HTML element.
    
    Parameters:
        book: BeautifulSoup object representing a single book
    
    Returns:
        dict: Book data or None if something goes wrong
    """
    try:
        title = book.h3.a['title']  # Book title (from <a title="...">)
        price = book.find('p', class_='price_color').text  # e.g., £53.74
        availability = book.find('p', class_='instock availability').text.strip()  # Remove whitespace
        rating_text = book.p['class'][1]  # e.g., 'Four' from class='star-rating Four'
        rating = convert_rating_to_number(rating_text)
        link = BOOK_BASE_URL + book.h3.a['href']  # Combine base with relative href
        thumbnail_url = THUMBNAIL_PREFIX + book.find('img')['src']  # Image URL
        thumbnail_path = save_thumbnail_image(thumbnail_url, title)

        return {
            'Title': title,
            'Price': price,
            'Availability': availability,
            'Rating': rating,
            'Link': link,
            'Thumbnail URL': thumbnail_url,
            'Thumbnail File Name': thumbnail_path
        }
    except Exception as e:
        logging.error(f"Failed to extract book data: {e}")
        return None

def extract_data_from_page(soup, page_num):
    """
    Extracts data for all books found on one page and adds them to the global list.
    
    Parameters:
        soup: Parsed BeautifulSoup object for one page
        page_num: Page number (used for logging only)
    """
    book_elements = soup.find_all('article', class_='product_pod')  # All book elements
    logging.info(f"Extracting {len(book_elements)} books from page {page_num}")

    for book in book_elements:
        book_data = extract_book_data(book)
        if book_data:
            books.append(book_data)

# ----------------------------------------------------------
# 🔁 MAIN SCRAPING LOOP
# ----------------------------------------------------------

def scrape_books(num_pages=10, delay=1):
    """
    Main function to scrape multiple pages.
    
    Parameters:
        num_pages (int): Number of pages to scrape
        delay (int): Time (in seconds) to wait between page requests
    """
    for page in range(1, num_pages + 1):
        url = BASE_URL.format(page)  # Insert page number into URL
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Check for HTTP errors
            soup = BeautifulSoup(response.content, 'html.parser')
            extract_data_from_page(soup, page)
            logging.info(f"Finished scraping page {page}")
        except Exception as e:
            logging.error(f"Failed to scrape page {page}: {e}")
        time.sleep(delay)  # Be polite to the server (don't spam requests)

# ----------------------------------------------------------
# 💾 SAVE DATA TO CSV
# ----------------------------------------------------------

def save_data():
    """
    Saves all collected book data into a CSV file using pandas.
    """
    df = pd.DataFrame(books)  # Convert list of dictionaries to table
    csv_path = 'data_sheet/books_data.csv'
    df.to_csv(csv_path, index=False)
    logging.info(f"Data saved to {csv_path}")

# ----------------------------------------------------------
# 🚀 RUN SCRIPT
# ----------------------------------------------------------

if __name__ == "__main__":
    scrape_books(num_pages=3, delay=1)
    save_data()

"""
============================================================
DESCRIPTION
------------------------------------------------------------
This Python script is a web scraper that extracts book data 
from the website: https://books.toscrape.com

Purpose:
- To practice and demonstrate beginner-friendly web scraping.
- To collect structured data (like title, price, rating, etc.)
  from multiple pages of an online bookstore.
- To save the data for analysis (CSV format) and download 
  thumbnail images of each book.

Features:
- Extracts: Title, Price, Availability, Rating (as number),
  Book link, Thumbnail URL, and saves image locally.
- Handles multiple pages (1 to 10 by default).
- Avoids downloading duplicate images.
- Logs all operations using the `logging` module.
- Saves results into a clean CSV file for further analysis.

============================================================
MAIN ALGORITHM FLOW
------------------------------------------------------------
1. SETUP & CONFIGURATION:
   - Import necessary libraries.
   - Define base URLs and folder paths.
   - Create output directories: `/images` and `/data_sheet`.

2. DEFINE HELPER FUNCTIONS:
   a. `convert_rating_to_number()`:
      - Converts rating words like 'Three' to 3.
   
   b. `sanitize_filename()`:
      - Removes special characters from book titles for safe filenames.

   c. `save_thumbnail_image()`:
      - Downloads and saves book thumbnail images.
      - Skips if image already exists.

   d. `extract_book_data()`:
      - Extracts details from each book element using BeautifulSoup.

   e. `extract_data_from_page()`:
      - Loops through all books on a given page and stores them.

3. SCRAPE MULTIPLE PAGES:
   - Loop through a given number of pages (default 10).
   - For each page:
       a. Fetch the HTML using `requests`.
       b. Parse with `BeautifulSoup`.
       c. Extract book data using defined functions.
       d. Wait a few seconds between pages to be polite.

4. SAVE DATA:
   - Store all collected book data in a `pandas` DataFrame.
   - Save it as a CSV file in `/data_sheet/books_data.csv`.

============================================================
SOFTWARE AND TECHNOLOGY USED
------------------------------------------------------------
Python 3.x

LIBRARIES:
- `requests`:
    - For downloading HTML content and images.
- `BeautifulSoup` (from `bs4`):
    - For parsing and navigating HTML structure.
- `pandas`:
    - For storing structured data and exporting to CSV.
- `os`:
    - For creating folders and handling file paths.
- `time`:
    - For adding delays between requests (good scraping etiquette).
- `logging`:
    - For displaying messages about the program's execution.

WEBSITE SCRAPED:
- https://books.toscrape.com

OUTPUT:
- `/images/`: Folder where book thumbnail images are saved.
- `/data_sheet/books_data.csv`: Final CSV containing all scraped book data.

============================================================
"""
