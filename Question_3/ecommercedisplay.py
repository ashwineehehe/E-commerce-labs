# Program: Create product list, add to cart, and display cart items

class Product:
    def __init__(self, pid, name, price):
        self.id = pid
        self.name = name
        self.price = price


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity


# --------- Product List ---------
products = [
    Product(1, "Smartphone", 25000),
    Product(2, "Laptop", 60000),
    Product(3, "Headphones", 3000),
    Product(4, "T-Shirt", 800),
    Product(5, "Book", 500)
]

# --------- Cart (Array/List) ---------
cart = []


def show_products():
    print("\n===== PRODUCT LIST =====")
    for p in products:
        print(f"ID: {p.id} | {p.name} | Rs. {p.price}")


def find_product(pid):
    for p in products:
        if p.id == pid:
            return p
    return None


def add_to_cart():
    show_products()

    try:
        pid = int(input("\nEnter Product ID to add to cart (0 to stop): "))
    except ValueError:
        print("Invalid input.")
        return

    if pid == 0:
        return

    product = find_product(pid)
    if product is None:
        print("Invalid product ID.")
        return

    try:
        qty = int(input("Enter quantity: "))
    except ValueError:
        print("Invalid quantity.")
        return

    if qty <= 0:
        print("Quantity must be positive.")
        return

    # Check if item already exists in cart
    for item in cart:
        if item.product.id == product.id:
            item.quantity += qty
            print("Updated quantity in cart.")
            return

    # Otherwise add new item
    cart.append(CartItem(product, qty))
    print("Product added to cart.")


def display_cart():
    print("\n===== CART ITEMS =====")
    if not cart:
        print("Cart is empty.")
        return

    for item in cart:
        print(f"{item.product.name} | Quantity: {item.quantity} | Price: Rs. {item.product.price}")


# --------- Main Program ---------
print("=== E-Commerce Store (Product List + Add to Cart + Display Cart) ===")

while True:
    print("\n1. Show Products")
    print("2. Add to Cart")
    print("3. View Cart Items")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_products()
    elif choice == "2":
        add_to_cart()
    elif choice == "3":
        display_cart()
    elif choice == "4":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Try again.")
