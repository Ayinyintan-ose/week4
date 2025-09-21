from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
database = client["e-commerce_shop"]

users = database["users"]
products = database["products"]

def add_new_product():
    product_name = input("Please enter the name of the new product: ")
    product_price = int(input("How much is the product: "))
    product_stocks = int(input("How many of this product is in stock: "))
    product = {"product_name": product_name, "product_price": product_price, "product_stock": product_stocks}
    result = products.insert_one(product)
    print(f"The product {product_name} has been added successfully.")

def product_stock():
    product_name = input("Enter the name of the product whose stock you wish to update: ")
    new_stock = int(input("Enter the new stock: "))
    result = products.update_one({"product_name": product_name}, {"$set": {"product_stock": new_stock}})
    if result.matched_count:
        print(f"Stock updated for product {product_name}")
    else:
        print(f"No product found with name {product_name}")

def delete_user():
    user_name = input("Enter the name of the user you would like to delete: ")
    result = users.delete_one({"user_name": user_name})
    if result.deleted_count:
        print(f"User {user_name} deleted")
    else:
        print(f"No user found with username {user_name}")

def find_product():
    product_name = input("Enter the name of the product you want to find: ")
    product = products.find_one({"product_name": product_name})
    if product:
        print("Product found:", product)
    else:
        print(f"No product found with name {product_name}")

def main():

    print("Welcome to your ecommerce shop.")

    while True:
        options = ["add new product", "update product stock", "delete a user","find a product", "quit"]
        for index, option in enumerate(options):
            print(f"{index + 1}. {option}")

        user_choice = input("What would you like to do today? ")

        if user_choice == "1":
            add_new_product()
        elif user_choice == "2":
            product_stock()
        elif user_choice == "3":
            delete_user()
        elif user_choice == "4":
            find_product()
        elif user_choice == "5":
            print("Existing... Bye!")
            break
        else:
            print("Please enter a valid option.")


if __name__ == "__main__":
    main()

