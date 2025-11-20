from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from models import db, Product, PriceHistory
from scraper import scrape_flipkart_search  
from datetime import datetime
     
     
app = Flask(__name__)
CORS(app)
from routes.product_routes import product_routes
app.register_blueprint(product_routes)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///price_tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
@app.route("/products_page")
def  view_product_page ():
    products = Product.query.all()
    print(products)
    return render_template("products.html" ,products= products)



@app.route('/')
def home():
    return " Price Tracker Backend is Running!"


\

@app.route("/product/<int:product_id>/history",  methods=["GET"])
def product_history_page(product_id):

    product = Product.query.get(product_id)
    if not product :
        return "Product not find" , 404
    history = [{"date": ph.date.strftime("%Y-%m-%d"), "price": ph.price} for ph in product.price_history]
    return render_template("product_history.html",  product=product, history=history)


    
 

@app.route('/test')
def test_api():
    return jsonify({"message": "API working successfully!", "status": "OK"})


@app.route("/scrape", methods=["GET", "POST"])
def scrape_route():
    # url = request.args.get("url") or (request.json and request.json.get("url"))
    
    # if not url:
    #     return jsonify({"error": "url is required (use ?url=... or JSON body)"}), 400

    # Call the new scraper that returns a list of products
    scraped_products = scrape_flipkart_search()
    
    
    if not scraped_products:
        return jsonify({"error": "No products found on this page"}), 422

    results = []

    for scraped in scraped_products:
        
        product = Product.query.filter_by(url=scraped["link"]).first()
        if product:
            latest_price = product.price_history[-1].price if product.price_history else None
            results.append({
                "message": "Product already exists",
                "product_id": product.id,
                "name": product.name,
                "latest_price": latest_price,
                "image": product.image,
                "url": product.url
            })
            continue

        new_product = Product(
            name=scraped.get("name") or "Unknown",
            url=scraped.get("link"),
            image=scraped.get("image"),
            source="Flipkart",
            price=scraped.get("price")
        )
        db.session.add(new_product)
        db.session.commit()

       
        price_entry = PriceHistory(
            product_id=new_product.id,
            price=scraped.get("price")
        )
        db.session.add(price_entry)
        db.session.commit()

        results.append({
            "message": "Scraped and saved",
            "product_id": new_product.id,
            "name": new_product.name,
            "latest_price": new_product.price,
            "image": new_product.image,
            "url": new_product.url
        })

    return jsonify(results), 200


@app.route("/price-history/<int:product_id>", methods=["GET"])
def get_price_history(product_id):
    product = Product.query.get(product_id)

    if not product:
        return jsonify({"error": "Product not found"}), 404

    history = []
    for ph in product.price_history: 
        history.append({
            "price": ph.price,
            "date": ph.date.strftime("%Y-%m-%d %H:%M")
        })

    return jsonify({
        "product_id": product.id,
        "name": product.name,
        "history": history
    }), 200


with app.app_context():
    
    products = Product.query.all()
    for p in products:
        print(f"ID: {p.id}, Name: {p.name}, Price: {p.price}")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
