# Inventory Management System - Flask REST API

## Overview

Inventory Management System is a Flask-based REST API application designed for a small retail business to manage product inventory.

The system allows employees to create, view, update, and delete inventory items through a RESTful API and a command-line interface (CLI). It also integrates with the OpenFoodFacts API to retrieve product information using a barcode and automatically supplement inventory records.

---

## Problem Statement

Small retail businesses need an efficient way to manage their products, track stock levels, and maintain accurate product information.

Manually entering product details can be time-consuming and error-prone. This application provides a simple inventory management solution by combining local inventory storage with external product data from OpenFoodFacts.

---

## Features

### Inventory Management

* View all inventory items
* View a single inventory item
* Add new inventory items
* Update product information
* Delete inventory items
* Search inventory products

### OpenFoodFacts API Integration

* Search products using a barcode
* Retrieve product details from OpenFoodFacts
* Automatically populate:
    * Product name
    * Brand
    * Product category
    * Description

### Data Storage

* Store inventory data in JSON format
* Automatically load inventory when the application starts
* Automatically save inventory changes

### REST API

Supports full CRUD operations:

* GET requests
* POST requests
* PATCH requests
* DELETE requests

### Command Line Interface

Users can manage inventory through a terminal-based interface.

---

## Technologies Used

* Python 3
* Flask
* REST API
* JSON
* Requests
* Pytest
* unittest.mock
* Command Line Interface (CLI)
* OpenFoodFacts API

---

## Project Structure

```

inventory-management/

├── app.py              # Flask REST API and OpenFoodFacts integration

├── cli.py              # Command line interface

├── inventory.json      # Inventory data storage

├── test_app.py         # API and integration tests

├── requirements.txt

├── README.md

└── .gitignore

```

---

## System Architecture

```

cli.py

↓ HTTP Requests

app.py

↓ reads/writes

inventory.json

↓ external request

OpenFoodFacts API

````

---

## Modules

## app.py

Handles:

* Flask application setup
* REST API routes
* CRUD operations
* Loading and saving inventory data
* OpenFoodFacts API communication


## cli.py

Provides the command-line user interface.

Users can:

* View inventory
* Add products
* Update products
* Delete products
* Search products


## inventory.json

Stores inventory records including:

* Product name
* Product code
* Brand
* Category
* Description
* Price
* Quantity


## test_app.py

Contains automated tests for:

* GET endpoints
* POST endpoint
* PATCH endpoint
* DELETE endpoint
* OpenFoodFacts API interaction

---

# Installation

## 1. Clone the repository

```bash
git clone https://github.com/ckwangechi/Retail-Inventory-Management-System.git
````

## 2. Navigate into the project folder

```bash
cd inventory-management
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

## Start Flask API

```bash
python app.py
```

The API will run on:

```
http://127.0.0.1:5000
```

---

## Run CLI Application

Open another terminal:

```bash
python cli.py
```

---

# API Endpoints

| Method | Endpoint             | Description                                 |
| ------ | -------------------- | ------------------------------------------- |
| GET    | `/inventory`         | Retrieve all inventory items                |
| GET    | `/inventory/<id>`    | Retrieve a single inventory item            |
| POST   | `/inventory`         | Add a new inventory item                    |
| PATCH  | `/inventory/<id>`    | Update an inventory item                    |
| DELETE | `/inventory/<id>`    | Delete an inventory item                    |
| GET    | `/product/<barcode>` | Retrieve product details from OpenFoodFacts |

---

# Example API Request

## Add Inventory Item

POST:

```
/inventory
```

Request body:

```json
{
    "product_name": "Organic Almond Milk",
    "product_code": "737628064502",
    "brand": "Silk",
    "product_category": "Plant Based Drinks",
    "description": "Filtered water and almonds",
    "price": 5.99,
    "quantity": 20
}
```

---

# CLI Menu

```
====== Inventory Management System ======

1. View all inventory items
2. View one inventory item
3. Add a new inventory item
4. Update inventory item
5. Delete inventory item
6. Search inventory items
7. Exit
```

---

# Testing

The project uses pytest for automated testing.

Run tests:

```bash
pytest
```

Tests include:

* Inventory retrieval
* Adding products
* Updating products
* Deleting products
* External API mocking

---

# Git Workflow

The project uses Git for version control.

Example workflow:

```bash
git add .

git commit -m "Add inventory API"

git push origin main
```

Feature branches can be created for separate features:

```
feature-api
feature-cli
feature-tests
```

---

# Future Improvements

* Replace JSON storage with SQLite/PostgreSQL database
* Add employee authentication
* Add product image support
* Add sales tracking
* Add inventory reports
* Add low-stock notifications
* Add web-based administrator dashboard

---

# Author

Christine Wangechi Karuga