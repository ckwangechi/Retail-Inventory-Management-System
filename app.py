from flask import Flask, request, jsonify
import json
import requests

app = Flask(__name__)

DATABASE = "inventory.json"

# load and save inventory
def load_inventory():
    try:
        with open(DATABASE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    
def save_inventory(inventory):
    with open(DATABASE, 'w') as f:
        json.dump(inventory, f, indent=4)

# CRUD

# GET all inventory items
@app.route('/inventory', methods=['GET'])
def get_inventory():
    inventory = load_inventory()
    return jsonify(inventory), 200

# GET one inventory item
@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_inventory_item(item_id):
    inventory = load_inventory()

    for item in inventory:
        if item['id'] == item_id:
            return jsonify(item), 200
        
    return jsonify({"error": "Item not found"}), 404

# POST a new inventory item
@app.route('/inventory', methods=['POST'])
def add_inventory_item():
    inventory = load_inventory()
    data = request.get_json()

    new_item = {
        "id": len(inventory) + 1,
        "product_name": data.get("product_name"),
        "product_code": data.get("product_code"),
        "brand": data.get("brand"),
        "product_category": data.get("product_category"),
        "description": data.get("description"),
        "price": data.get("price"),
        "quantity": data.get("quantity"),
    }

    inventory.append(new_item)
    save_inventory(inventory)

    return jsonify(new_item), 201

# PATCH an inventory item
@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_inventory_item(item_id):
    inventory = load_inventory()
    data = request.get_json()

    for item in inventory:
        if item['id'] == item_id:
            for key in data:
                if key in item:
                    item[key] = data[key]

            save_inventory(inventory)
            return jsonify(item), 200
        
    return jsonify({"error": "Item not found"}), 404

# DELETE an inventory item
@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_inventory_item(item_id):
    inventory = load_inventory()

    for item in inventory:
        if item['id'] == item_id:
            inventory.remove(item)
            save_inventory(inventory)
            return jsonify({"message": "Item deleted"}), 200
        
    return jsonify({"error": "Item not found"}), 404


# API
@app.route('/api/inventory', methods=['GET'])
def get_product(barcode):
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"
    response = requests.get(url)

    if response.status_code != 200:
        return jsonify({"error": "Failed to fetch product data"}), response.status_code

    data = response.json()
    if data.get("status") != 1:
        return jsonify({"error": "Product not found"}), 404
    
    product = data["product"]
    product_data = {
        "product_name": product.get("product_name"),
        "product_code": product.get("code"),
        "brand": product.get("brands"),
        "product_category": product.get("categories"),
        "description": product.get("generic_name"),
    }

    return jsonify(product_data), 200


# Run Flask
if __name__ == '__main__':
    app.run(debug=True)