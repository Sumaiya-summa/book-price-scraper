# Book Price Scraper

A Python script that collects data of all books from books.toscrape.com and saves it to a CSV file.

## Features
- Goes through all pages by following the "next" button until the last page
- Collects title, price, rating, image link and page link of every book
- Converts price to a number (removes the currency symbol) and rating to a number from 1 to 5
- Uses try/except, so the script does not crash if a network or site error happens

## Technologies
- Python
- requests
- BeautifulSoup (bs4)
- csv, time, urllib.parse (urljoin)

## How to Run
1. Download or clone this repository
2. Open a terminal in the project folder
3. Install the required libraries:
   `pip install -r requirements.txt`
4. Run the script:
 `python book_scraper.py`
5. A file named `books.csv` will be created in the same folder

## Output
The CSV file has 5 columns and can be opened in Excel:
1. Title
2. Price(GBP)
3. Rating(out of 5)
4. Link of Image
5. Link of Page

See `sample_output.csv` for an example (first 20 books).