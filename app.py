from flask import Flask, jsonify, request
from functools import wraps

app = Flask(__name__)

orders = [
    {"id": 1, "item": "Laptop", "customer": "Juan"},
    {"id": 2, "item": "Phone", "customer": "Maria"}
]

VALID_TOKEN = "quantum_secret_token_123"

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({"message": "Unauthorized"}), 401
        
        try:
            token = auth_header.split(" ")[1]
        except IndexError:
            return jsonify({"message": "Unauthorized"}), 401
        
        if token != VALID_TOKEN:
            return jsonify({"message": "Unauthorized"}), 401
            
        return f(*args, **kwargs)
    
    return decorated

@app.route('/orders', methods=['GET'])
@token_required
def get_orders():
    return jsonify(orders)

@app.route('/orders/<int:id>', methods=['DELETE'])
@token_required
def delete_order(id):
    return jsonify({"message": "Order deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)