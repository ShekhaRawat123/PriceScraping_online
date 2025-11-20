from flask import Blueprint, jsonify
from models import Product, PriceHistory, db

product_routes = Blueprint('product_routes', __name__)

@product_routes.route("/products", methods=["GET"])
def get_all_product():
    products = Product.query.all()
    data = []
    for p in products:
        data.append({
            "id": p.id,
            "name": p.name,
            "price": p.price,
            "url": p.url,  # Include the product URL
            "image": p.image
        })
    return jsonify(data), 200

@product_routes.route("/products/<int:product_id>/history", methods=['GET'])
def get_price_history(product_id):
    product = Product.query.get(product_id)
    if not product:
        return jsonify({"error": "Product not found"}), 404

    history = PriceHistory.query.filter_by(product_id=product_id).order_by(PriceHistory.date.asc()).all()  # Fixed .all()
    history_list = []
    for h in history:
        history_list.append({
            "date": h.date.strftime("%d-%m-%Y %H:%M"),
            "price": h.price
        })

    return jsonify({
        "product_id": product.id,
        "product_name": product.name,
        "history": history_list
    })

 

    
