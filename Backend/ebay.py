from playwright.sync_api import sync_playwright
from flask import Flask, jsonify

def scrape_flipkart_search(url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        
        # Pretend to be a real browser
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                       "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 800}
        )
        
        page = context.new_page()
        
        print("Opening page...")
        page.goto(url, wait_until="domcontentloaded")
        
        # Your existing selector
        selector = ".srp-results.srp-list.clearfix"
        container = page.locator(selector)
        
        # Get all <span> elements with price inside the container
        prices = container.locator("span.s-card__price")
        total = prices.count()
        print(f"Found {total} prices:")
        
        for i in range(total):
            price_text = prices.nth(i).inner_text().strip()
            print(f"Product {i+1} price:", price_text)
        
        browser.close()


# Test
url = "https://www.ebay.com/sch/i.html?_nkw=laptop+under+5000&_sacat=0&_from=R40&_trksid=p2334524.m570.l1313&_odkw=laptop+under+500"
scrape_flipkart_search(url)
