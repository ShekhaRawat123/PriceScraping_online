💰 Price Tracker — Prototype

Status: Prototype — backend-first, demo-ready
Scope: Scrapes product info (laptop) from saved eBay/Flipkart HTML and stores product + price history in SQLite. Frontend uses Flask + Jinja templates for a simple dashboard and Chart.js for history.

Important: This is a prototype. At the moment the scraper reads saved HTML files (a single product page / search page you provide) rather than crawling live websites. That lets you test reliably without running Playwright against live sites.

Features (what this prototype already does)

Scrapes product data (name, price, image, product URL) from a saved HTML file of an eBay/Flipkart product/search page.

Saves product record into SQLite (price_tracker.db) with Product and PriceHistory.

Minimal Flask frontend:

/products_page — shows products in a table

/product/<id>/history — shows price history (Chart.js)

Simple REST endpoints for testing:

GET /view-products (JSON of all products)

GET /product/<id>/history (JSON/HTML view)
