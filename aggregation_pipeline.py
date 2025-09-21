from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
database = client["ecommerce_shop"]

orders = database["orders"]

def total_revenue():
    pipeline = [
        {"$group": {"_id": None, "total_revenue": {"$sum": "$total"}}}
    ]
    result = list(orders.aggregate(pipeline))
    if result:
        print("Total revenue from all orders:", result[0]["total_revenue"])
    else:
        print("No orders found.")

def top_3_products():
    pipeline = [
        {"$unwind": "$items"},  # flatten array of products
        {"$group": {"_id": "$items", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 3}
    ]
    results = list(orders.aggregate(pipeline))
    print("Top 3 most purchased products:")
    for r in results:
        print(f"{r['_id']} - {r['count']} purchases")

def user_order_summary():
    pipeline = [
        {"$group": {"_id": "$user_name", "orders_count": {"$sum": 1}, "total_spend": {"$sum": "$total"}}}
    ]
    results = list(orders.aggregate(pipeline))
    print("\n User order summary:")
    for r in results:
        print(f"User: {r['_id']}, Orders: {r['orders_count']}, Total Spend: {r['total_spend']}")

def main():

    print("E-commerce Analytics CLI")

    while True:
        options = ["Get total revenue", "Get top 3 most purchased products", "Get user order summary", "Exit"]

        for index, option in enumerate(options):
            print(f"{index + 1}. {option}")

        choice = input("Enter your choice: ")

        if choice == "1":
            total_revenue()
        elif choice == "2":
            top_3_products()
        elif choice == "3":
            user_order_summary()
        elif choice == "4":
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()
