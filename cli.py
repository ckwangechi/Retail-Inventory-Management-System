import requests

BASE_URL = "http://127.0.0.1:5000"

# print("CLI started")

def menu():
    while True:
        print("\nInventory Management System")
        print("1. View all inventory items")
        print("2. View one inventory item")
        print("3. Add a new inventory item")
        print("4. Update inventory item")
        print("5. Delete inventory item")
        print("6. Search inventory items")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            response = requests.get(f"{BASE_URL}/inventory")
            for item in response.json():
                print(item)

        elif choice == '2':
            item_id = input("Enter item ID: ")
            response = requests.get(f"{BASE_URL}/inventory/{item_id}")
            print(response.json())

        elif choice == '3':
            barcode = input("Enter product code: ")
            product_response = requests.get(f"{BASE_URL}/product/{barcode}")
            if product_response.status_code != 200:
                print("Product not found.")
                continue

            product = product_response.json()

            print("\nProduct Found:")
            print("------------------")
            print(
                "Name:", product["product_name"]
            )
            print(
                "Brand:", product["brand"]
            )
            price = float(input("Enter price: "))
            quantity = int(input("Enter quantity: "))

            new_item = {
                "product_name": product["product_name"],
                "product_code": product["product_code"],
                "brand": product["brand"],
                "product_category": product["product_category"],
                "description": product["description"],
                "price": price,
                "quantity": quantity,
            }
            response = requests.post(f"{BASE_URL}/inventory", json=new_item)
            print(response.json())

        elif choice == '4':
            item_id = input("Enter item ID to update: ")
            price = input("Enter new price (leave blank to skip): ")
            quantity = input("Enter new quantity (leave blank to skip): ")
            update_data = {}

            if price:
                update_data["price"] = float(price)
            if quantity:
                update_data["quantity"] = int(quantity)

            response = requests.patch(f"{BASE_URL}/inventory/{item_id}", json=update_data)
            print(response.json())

        elif choice == '5':
            item_id = input("Enter item ID to delete: ")
            response = requests.delete(f"{BASE_URL}/inventory/{item_id}")
            print(response.json())

        elif choice == '6':
            keyword = input("Enter search term: ")
            response = requests.get(f"{BASE_URL}/inventory")
            items = response.json()
            results = [
                item for item in items
                if keyword in item["product_name"].lower()
            ]
            if results:
                for item in results:
                    print(item)
            else:
                print("No products found.")

        elif choice == '7':
            print("Exiting the program.")

            break
            
        else:
            print("Invalid choice. Please try again.")

# Flask
if __name__ == "__main__":
    menu()