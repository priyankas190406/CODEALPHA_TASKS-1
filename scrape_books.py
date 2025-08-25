import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://books.toscrape.com/"
CATEGORY_URL = BASE_URL + "catalogue/category/books/"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

book_data = []

def get_rating(star_class):
    rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
    return rating_map.get(star_class, 0)

def scrape_category(category_name, category_link):
    page_num = 1
    while True:
        url = category_link.replace("index.html", f"page-{page_num}.html") if page_num > 1 else category_link
        res = requests.get(url, headers=HEADERS)
        if res.status_code != 200:
            break  # No more pages

        soup = BeautifulSoup(res.text, 'html.parser')
        books = soup.find_all('article', class_='product_pod')
        if not books:
            break

        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text.strip()
            availability = book.find('p', class_='instock availability').text.strip()
            rating_class = book.p['class'][1]
            rating = get_rating(rating_class)

            book_data.append({
                'Title': title,
                'Price': price,
                'Availability': availability,
                'Rating': rating,
                'Category': category_name
            })
        page_num += 1
        time.sleep(1)

# Step 1: Get all category links
response = requests.get(BASE_URL, headers=HEADERS)
soup = BeautifulSoup(response.text, 'html.parser')

category_section = soup.find('ul', class_='nav nav-list').find('ul')
category_links = category_section.find_all('a')

# Step 2: Loop through each category
for cat in category_links:
    category_name = cat.text.strip()
    category_href = cat['href']
    full_link = BASE_URL + category_href
    print(f"🔍 Scraping category: {category_name}")
    scrape_category(category_name, full_link)

# Step 3: Save to CSV
df = pd.DataFrame(book_data)
df.to_csv("books_by_category.csv", index=False)

print("✅ Sector-wise scraping complete! Saved as 'books_by_category.csv'")
