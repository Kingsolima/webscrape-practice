import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://www.passiton.com/inspirational-quotes"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

response = requests.get(url, headers=headers, timeout=20)
print("status:", response.status_code, "len:", len(response.text))

soup = BeautifulSoup(response.text, "html.parser")
quotes = []

quote_boxes = soup.select("div.col-6.col-lg-3")
print("boxes found:", len(quote_boxes))

for box in quote_boxes:
    try:
        # PassItOn often stores quote text in the img 'alt' attribute
        img_tag = box.find('img')
        quote_text = img_tag['alt'].split(' #') if img_tag and 'alt' in img_tag.attrs else ["", ""]
        
        quote = {
            'theme': box.h5.text.strip() if box.h5 else "No Theme",
            'image_url': img_tag['src'] if img_tag else "No Image",
            'lines': quote_text[0],
            'author': quote_text[1] if len(quote_text) > 1 else "Unknown"
        }
        quotes.append(quote)
    except Exception as e:
        continue

# Display first 5
for q in quotes[:5]:
    print(q)

import csv

filename = "quotes.csv"
with open(filename, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=['theme', 'image_url', 'lines', 'author'])
    writer.writeheader()
    for quote in quotes:
        writer.writerow(quote)