# Program: Create product list, add to wish list, and display wish list items

class Product:
    def __init__(self, pid, name, price):
        self.id = pid
        self.name = name
        self.price = price


# --------- Product List (Array) ---------
products = [
    Product(1, "Smartphone", 25000),
    Product(2, "Laptop", 60000),
    Product(3, "Headphones", 3000),
    Product(4, "T-Shirt", 800),
    Product(5, "Book", 500)
]

# --------- Wish List (Array) ---------
wishlist = []


def show_products():
    print("\n===== PRODUCT LIST =====")
    for p in products:
        print(f"ID: {p.id} | {p.name} | Rs. {p.price}")


def find_product_by_id(pid):
    for p in products:
        if p.id == pid:
            return p
    return None


def add_to_wishlist():
    show_products()
    try:
        pid = int(input("\nEnter Product ID to add to wish list (0 to stop): "))
    except ValueError:
        print("Invalid input.")
        return

    if pid == 0:
        return

    product = find_product_by_id(pid)
    if product is None:
        print("Invalid product ID.")
        return

    # Prevent duplicates in wishlist
    if product in wishlist:
        print("Item already exists in wish list.")
        return

    wishlist.append(product)
    print(f"{product.name} added to wish list.")


def display_wishlist():
    print("\n===== WISH LIST ITEMS =====")
    if not wishlist:
        print("Wish list is empty.")
        return

    for p in wishlist:
        print(f"{p.name} | Price: Rs. {p.price}")


# --------- Main Program ---------
print("=== E-Commerce Store (Product List + Wish List Feature) ===")

while True:
    print("\n1. Show Product List")
    print("2. Add Product to Wish List")
    print("3. View Wish List")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_products()
    elif choice == "2":
        add_to_wishlist()
    elif choice == "3":
        display_wishlist()
    elif choice == "4":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Try again.")
