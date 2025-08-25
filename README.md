# Web Scraper 
A Python project for scraping book details from https://books.toscrape.com/  
Extracts book title, price, rating, availability, and category sector-wise.
## Technologies Used
- Python 3
- Requests
- BeautifulSoup
- Pandas
## Output
- **books_by_category.csv**: Contains all the scraped book data
## Data Fields
- Title
- Price
- Availability
- Rating (out of 5)
- Category
## How to Run
```bash
pip install -r requirements.txt
python scrape_books.py
