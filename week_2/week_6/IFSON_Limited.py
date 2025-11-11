goods = [
    {"name": "Everstart", "price": 87000, "category": "75ah Battery", "quantity": 500, "date_of_arrival": "25/1/2024"},
    {"name": "Sebang", "price": 85000, "category": " 75ah Battery", "quantity": 200, "date_of_arrival": "17/7/2024"},
    {"name": "Asimco Hilux 2009 Brake pad", "price": 15000, "category": "Brake pad", "quantity": 500, "date_of_arrival": "19/8/2024"},
    {"name": "Arnold", "price": 65000, "category": " 75ah Battery", "quantity": 1000, "date_of_arrival": "30/10/2024"},
    {"name": " Asimco 2005 corolla shoe brake", "price": 10000, "category": "Brake shoe", "quantity": 150, "date_of_arrival": "30/10/2024"},
    {"name": " Thundermax", "price": 64000, "category": " 75ah Battery", "quantity": 500, "date_of_arrival": "20/1/2025"},
    {"name": " Aero force", "price": 89000, "category": " 75ah Battery", "quantity": 200, "date_of_arrival": "10/3/2025"},
    {"name": " Everstart", "price": 98000, "category": " 100ah Battery", "quantity": 150, "date_of_arrival": "15/3/2025"},
    {"name": " Asimco 2018 camry shoe brake", "price": 20000, "category": "Brake shoe", "quantity": 250, "date_of_arrival": "14/05/2025"},
    {"name": " Asimco 2013 accord shoe brake", "price": 15000, "category": "Brake pad", "quantity": 100, "date_of_arrival": "30/06/2025"},
    {"name": " Asimco Rx-350 Brake pad", "price": 25000, "category": "Brake pad", "quantity": 350, "date_of_arrival": "30/06/2025"},
    {"name": " C-Royal", "price": 63500, "category": "Battery", "quantity": 1200, "date_of_arrival": "30/10/2025"},
]


def add_goods():
    name = input("Enter product name: ").strip()
    category = input("Enter category: ").strip()
    price = int(input("Enter price: "))
    date_of_arrival = input("Enter date_of_arrival (dd-mm-yyyy): ")
    quantity = int(input("Enter quantity: "))


    goods.append({
        "name": name,
        "price": price,
        "category": category,
        "date_of_arrival": date_of_arrival,
        "quantity": quantity,
    }) 


    print("name" + " added successfully!\n")

def display_goods():
    print(f"{"==" * 20}\nIFSON Limited.\n{"==" * 20}")
    for good in goods:
        print("name:", good["name"],
              "  price: ",  good["price"],
              "  category:", good["category"],
              "  date_of_arrival:", good["date_of_arrival"],
              "  quantity:", good["quantity"])


def calculate_goods():
    total = sum(good["quantity"] for good in goods)
    print("Total number of good in inventory", total)


def search_goods():
    keyword = input("Enter name or category to search: ").strip().lower()
    print(f"{"==" * 10}\ngoods\n{"==" * 10}")

    found = False
    for good in goods:
        if keyword in good["name"].lower() or keyword in goods["category"].lower():
            print(f"\nname: {good["name"]}"),
            print(f"\ncategory: {good["category"]}"),
            print(f"\nprice: {good["price"]}"),
            print(f"\ndate_of_arrival: {good["date_of_arrival"]}"),
            print(f"\nquantity: {good["quantity"]}")
            found = True

            if not found:
                print("No matching goods found.")

def main():
    print(f"{"==" * 12}\nIFSON Limited.\n{"==" * 12}")
    while True:
        print(f"1. Add Goods \n2. View Inventory\n3. Calculate Total Number of Goods\n4. Search by Name or Category \n5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_goods()
        elif choice == "2":
            display_goods()
        elif choice == "3":
            calculate_goods()
        elif choice == "4":
            search_goods()
        elif choice == "5":
            print("Thank you... Goodbye!\n")
            break
        else:
            print("Unavailable at the moment. Please select from 1 to 5.\n")


main()                                





