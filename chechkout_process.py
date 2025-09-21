from pymongo import MongoClient
from pymongo.errors import PyMongoError
from bson import ObjectId

client = MongoClient("mongodb://localhost:27017/?replicaSet=rs0")
db = client["ecommerce_shop"]

users = db["users"]
products = db["products"]
orders = db["orders"]

def list_products():
    for p in products.find():
        print(f"ID: {p['_id']}, Name: {p['product_name']}, Price: {p['product_price']}, Stock: {p['product_stock']}")

def checkout(user_id, cart):
    with client.start_session() as session:
        try:
            with session.start_transaction():

                for item in cart:
                    product = products.find_one({"_id": ObjectId(item["product_id"])}, session=session)
                    if not product:
                        raise Exception(f"Product {item['product_id']} does not exist.")
                    if product["product_stock"] < item["quantity"]:
                        raise Exception(f"Not enough stock for {product['product_name']}. Available: {product['product_stock']}")

                for item in cart:
                    products.update_one(
                        {"_id": ObjectId(item["product_id"])},
                        {"$inc": {"product_stock": -item["quantity"]}},
                        session=session
                    )

                total_price = sum(
                    products.find_one({"_id": ObjectId(item["product_id"])}, session=session)["product_price"] * item["quantity"]
                    for item in cart
                )

                order = {
                    "user_id": ObjectId(user_id),
                    "items": cart,
                    "total": total_price,
                    "status": "pending"
                }
                orders.insert_one(order, session=session)

                print(f"Order successfully placed for user {user_id}. Total: {total_price}")

        except PyMongoError as e:
            print("Transaction aborted due to MongoDB error:", e)
        except Exception as e:
            print("Checkout failed:", e)

def checkout_cli():
    user_id = input("Enter your user ID: ")

    cart = []
    while True:
        list_products()
        product_id = input("\nEnter product ID to add to cart (or 'done' to finish): ")
        if product_id.lower() == "done":
            break
        quantity = int(input("Enter quantity: "))
        cart.append({"product_id": product_id, "quantity": quantity})

    if not cart:
        print("Cart is empty. Cannot place order.")
        return

    checkout(user_id, cart)

def main():

    print("E-commerce Checkout CLI")

    while True:
        options =["View Products", " Place Order", "Exit"]

        for index, option in enumerate(options):
            print(f"{index + 1}. {option}")

        choice = input("Choose an option: ")

        if choice == "1":
            list_products()
        elif choice == "2":
            checkout_cli()
        elif choice == "3":
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice. Please enter 1-3.")

if __name__ == "__main__":
    main()
