import json
import pytest
from unittest.mock import patch

import app


# Temporary inventory data for testing
TEST_DATA = [
    {
        "id": 1,
        "product_name": "Test Milk",
        "product_code": "123456",
        "brand": "Test Brand",
        "product_category": "Milk",
        "description": "Test product",
        "price": 4.99,
        "quantity": 10
    }
]


@pytest.fixture
def client(tmp_path):

    # Create temporary inventory file
    test_file = tmp_path / "inventory.json"

    with open(test_file, "w") as file:
        json.dump(TEST_DATA, file)


    # Replace app database file
    app.DATABASE = str(test_file)

    app.app.testing = True

    return app.app.test_client()



# -------------------------
# GET Tests
# -------------------------

def test_get_inventory(client):

    response = client.get("/inventory")

    assert response.status_code == 200

    data = response.get_json()

    assert len(data) == 1



def test_get_single_item(client):

    response = client.get("/inventory/1")

    assert response.status_code == 200

    data = response.get_json()

    assert data["product_name"] == "Test Milk"



# -------------------------
# POST Test
# -------------------------

def test_add_inventory_item(client):

    new_item = {

        "product_name": "Apple Juice",
        "product_code": "999999",
        "brand": "Fresh",
        "product_category": "Juice",
        "description": "Apple juice",
        "price": 3.50,
        "quantity": 5
    }


    response = client.post(
        "/inventory",
        json=new_item
    )


    assert response.status_code == 201

    data = response.get_json()

    assert data["product_name"] == "Apple Juice"



# -------------------------
# PATCH Test
# -------------------------

def test_update_inventory_item(client):

    update = {

        "price": 6.99,
        "quantity": 20

    }


    response = client.patch(
        "/inventory/1",
        json=update
    )


    assert response.status_code == 200


    data = response.get_json()


    assert data["price"] == 6.99

    assert data["quantity"] == 20



# -------------------------
# DELETE Test
# -------------------------

def test_delete_inventory_item(client):

    response = client.delete(
        "/inventory/1"
    )


    assert response.status_code == 200


    response = client.get(
        "/inventory/1"
    )


    assert response.status_code == 404



# -------------------------
# OpenFoodFacts API Test
# -------------------------

@patch("app.requests.get")
def test_openfoodfacts_api(mock_get, client):


    mock_get.return_value.status_code = 200


    mock_get.return_value.json.return_value = {

        "status": 1,

        "product": {

            "product_name":
                "Organic Almond Milk",

            "brands":
                "Silk",

            "categories":
                "Plant Based Drinks",

            "ingredients_text":
                "Water, almonds"

        }

    }


    response = client.get(
        "/product/123456"
    )


    assert response.status_code == 200


    data = response.get_json()


    assert data["product_name"] == "Organic Almond Milk"

    assert data["brand"] == "Silk"