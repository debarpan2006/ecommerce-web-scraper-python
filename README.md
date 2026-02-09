# 🛒 E-commerce Web Scraper (Python)

This project extracts **product names, prices, and ratings** from an online store and saves the data into a **CSV file**.

⚠️ The scraper uses **Books to Scrape** — a legal practice website made specifically for learning web scraping.

## 🚀 Features
- Scrapes product title
- Extracts price
- Gets star rating
- Saves data into `products.csv`

## ▶️ How to Run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the scraper:

```bash
python scraper.py
```

3. The scraped data will be saved in `products.csv`

## 📁 Output Format

| Product Name | Price | Rating |
|-------------|------|--------|
| Book Title | £51.77 | Three |

## 📚 Learning Concepts
- Web scraping with `requests`
- HTML parsing with `BeautifulSoup`
- Writing data to CSV files
