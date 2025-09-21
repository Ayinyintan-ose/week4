from pymongo import MongoClient
from datetime import datetime
import pprint

client = MongoClient("mongodb://localhost:27017/")
database = client["ecommerce"]

users = database["users"]
products = database["products"]
orders = database["orders"]

def database_data():
    if users.count_documents({}) == 0:
        users.insert_many([
            {
            "name": "Ayinyintan Oresanya",
            "email": "ose@gmail.com",
            "phone": "12345",
            "address": {"country": "Nigeria", "state": "Lagos", "street": "7 Grand Rd"},
            "date_of_creation": datetime.now()
            },
            {
                "name": "Janet Pius",
                "email": "pius@gmail.com",
                "phone": "57889",
                "address": {"country": "America", "state": "Nashville", "street": "1 Jolly land avenue"},
                "date_of_creation": datetime.now()
            },
            {
                "name": "Helen Johnson",
                "email": "helson@gmail.com",
                "phone": "27890",
                "address": {"country": "Brazil", "state": "Brasilia", "street": "33 Rio lane"},
                "date_of_creation": datetime.now()
            }
        ])

    if products.count_documents({}) == 0:
        products.insert_many([
            {"name": "Wireless Mouse", "description": "Ergonomic wireless mouse", "product_price": 7500, "stock": 20,
             "category": "Electronics", "date_of_creation": datetime.now()},
            {"name": "Mechanical Keyboard", "description": "RGB backlit keyboard", "product_price": 15000, "stock": 15,
             "category": "Electronics", "date_of_creation": datetime.now()},
            {"name": "Laptop Stand", "description": "Adjustable aluminum stand", "product_price": 12000, "stock": 10,
             "category": "Accessories", "date_of_creation": datetime.now()},
            {"name": "USB-C Charger", "description": "Fast charging adapter", "product_price": 5000, "stock": 25,
             "category": "Electronics", "date_of_creation": datetime.now()},
            {"name": "Noise Cancelling Headphones", "description": "Wireless over-ear headphones", "product_price": 35000,
             "stock": 8, "category": "Electronics", "date_of_creation": datetime.now()}
        ])

    if orders.count_documents({}) == 0:

        user1 = users.find_one({"name": "Ayinyintan Oresanya"})
        user2 = users.find_one({"name": "Janet Pius"})
        mouse = products.find_one({"name": "Wireless Mouse"})
        laptop_stand = products.find_one({"name": "Laptop Stand"})
        charger = products.find_one({"name": "USB-C Charger"})

        orders.insert_many([
            {

                "user_id": user1["_id"],
                "products": [
                    {"product_id": mouse["_id"], "quantity": 2, "product_price": mouse["price"]},
                    {"product_id": laptop_stand["_id"], "quantity": 1, "product_price": laptop_stand["price"]}
                ],
                "total": (2 * mouse["product_price"]) + laptop_stand["product_price"],
                "status": "pending",
                "date_of_creation": datetime.now()
            },
            {
                "user_id": user2["_id"],
                "products": [
                    {"product_id": charger["_id"], "quantity": 3, "product_price": charger["product_price"]}
                ],
                "total": 3 * charger["product_price"],
                "status": "shipped",
                "date_of_creation": datetime.now()
            }])

def view_users():
    for user in users.find():
        pprint.pprint(user)

def view_products():
    for product in products.find():
        pprint.pprint(product)

def view_orders():
    for order in orders.find():
        pprint.pprint(order)

def main():
    database_data()

    print("Welcome to your ecommerce page.")

    while True:
        options = ["view users", "view products", "view orders", "quit"]
        for index, option in enumerate(options):
            print(f"{index + 1}. {option}")

        user_choice = input("What would you like to do today? ")

        if user_choice == "1":
            view_users()
        elif user_choice == "2":
            view_products()
        elif user_choice == "3":
            view_orders()
        elif user_choice == "4":
            print("Existing... Bye!")
            break
        else:
            print("Please enter a valid option.")

if __name__ == "__main__":
    main()
