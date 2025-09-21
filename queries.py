from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
database = client["e-commerce_shop"]

orders = database["orders"]
products = database["products"]

def expensive_product():
    results = products.find({"product_price": {"$gt": 50}})
    for product in results:
        print(product)

def pending_orders():
        results = orders.find({"status": "pending"})
        for order in results:
            print(order)

def find_products_by_category():
        results = products.find({"category": {"$in": ["electronics", "books"]}})
        for product in results:
            print(product)

def main():
    print("Query Menu")
    while True:
        options = ["Find all products with price > 50", "Find all orders with status 'pending'",
                   "Find all products in category 'electronics' or 'books'", "Exit"]

        for index, option in enumerate(options):
            print(f"{index + 1}. {option}")

        choice = input("Enter your choice: ")

        if choice == "1":
            expensive_product()
        elif choice == "2":
            pending_orders()
        elif choice == "3":
            find_products_by_category()
        elif choice == "4":
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 4.")

if __name__ == "__main__":
    main()