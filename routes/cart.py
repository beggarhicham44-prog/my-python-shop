from flask import Blueprint, request, jsonify
from routes.products import token_required
from pymongo import MongoClient
import os

bp = Blueprint('cart', __name__, url_prefix='/api/cart')
client = MongoClient(os.getenv('MONGO_URI'))
db = client['ecommerce']

@bp.route('/', methods=['GET'])
@token_required
def get_cart():
    user_id = request.user['id']
    cart = db.carts.find_one({'user_id': user_id}) or {'items': []}
    return jsonify(cart['items'])

@bp.route('/add', methods=['POST'])
@token_required
def add_to_cart():
    user_id = request.user['id']
    item = request.json
    db.carts.update_one(
        {'user_id': user_id},
        {'$push': {'items': item}},
        upsert=True
    )
    return jsonify({'message': 'Added'})

@bp.route('/checkout', methods=['POST'])
@token_required
def checkout():
    user_id = request.user['id']
    # Process payment (integrate Stripe here)
    db.carts.update_one({'user_id': user_id}, {'$set': {'items': []}})
    return jsonify({'message': 'Checkout successful'})
