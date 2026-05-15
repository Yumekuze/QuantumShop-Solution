from flask import Flask, jsonify
from functools import lru_cache
import time

app = Flask(__name__)

#@lru_cache(maxsize=32)
def get_products_from_database():
    time.sleep(5)
    return [
        {"id": 1, "name": "Laptop", "price": 50000},
        {"id": 2, "name": "Phone", "price": 25000},
        {"id": 3, "name": "Headset", "price": 3000}
    ]

@app.route('/products', methods=['GET'])
def get_products():
    products = get_products_from_database()
    return jsonify(products)

if __name__ == '__main__':
    app.run(debug=True)