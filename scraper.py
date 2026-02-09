# E-commerce Product Scraper
# Extracts product names, prices, and ratings and saves to CSV

import requests
from bs4 import BeautifulSoup
import csv

URL = "https://books.toscrape.com/"  # Practice website for scraping


def scrape_products():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")

    products = soup.find_all("article", class_="product_pod")
    data = []

    for product in products:
        name = product.h3.a["title"]
        price = product.find("p", class_="price_color").text.strip()
        rating_class = product.find("p", class_="star-rating")["class"][1]

        data.append([name, price, rating_class])

    return data


def save_to_csv(data, filename="products.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Product Name", "Price", "Rating"])
        writer.writerows(data)


def main():
    print("Scraping product data...")
    products = scrape_products()
    save_to_csv(products)
    print("Data saved to products.csv")


if __name__ == "__main__":
    main()
