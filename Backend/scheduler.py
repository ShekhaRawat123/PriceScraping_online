from apscheduler.schedulers.background import BackgroundScheduler
from app import app
from models import db, Product, PriceHistory
from scraper import scrape_flipkart_search
from datetime import datetime
import time

def scrape_all_products():
    with app.app_context():
        products = Product.query.all()
        for p in products:
            print(f"Scraping products from page: {p.url}")
            try:
                scraped_products = scrape_flipkart_search(p.url)  # returns a list now

                if not scraped_products:
                    print(f"No products found on {p.url}")
                    continue

                for scraped in scraped_products:
                    # Use product link as unique identifier
                    existing_product = Product.query.filter_by(url=scraped["link"]).first()

                    if existing_product:
                        # Check if price changed
                        if existing_product.price != scraped["price"]:
                            existing_product.price = scraped["price"]
                            db.session.commit()

                            # Add new price history
                            history = PriceHistory(
                                product_id=existing_product.id,
                                price=scraped["price"],
                                date=datetime.now()
                            )
                            db.session.add(history)
                            db.session.commit()
                            print(f"Updated price for {existing_product.name}: {scraped['price']}")
                        else:
                            print(f"No change in price for {existing_product.name}")
                    else:
                        # Save new product
                        new_product = Product(
                            name=scraped.get("name") or "Unknown",
                            url=scraped.get("link"),
                            image=scraped.get("image"),
                            source="Flipkart",
                            price=scraped.get("price")
                        )
                        db.session.add(new_product)
                        db.session.commit()

                        # Add price history
                        history = PriceHistory(
                            product_id=new_product.id,
                            price=scraped.get("price"),
                            date=datetime.now()
                        )
                        db.session.add(history)
                        db.session.commit()
                        print(f"Saved new product: {new_product.name}")

            except Exception as e:
                print(f"Failed to scrape {p.url}: {e}")

# Scheduler setup
scheduler = BackgroundScheduler()
scheduler.add_job(scrape_all_products, 'interval', hours=24)
scheduler.start()

print("Scheduler started. Press Ctrl+C to exit.")

# Keep script running
try:
    while True:
        time.sleep(60)
except (KeyboardInterrupt, SystemExit):
    scheduler.shutdown()
