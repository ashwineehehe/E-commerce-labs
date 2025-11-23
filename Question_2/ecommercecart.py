# Program: Add to cart and checkout in an e-commerce store

class Product:
    def __init__(self, pid, name, price):
        self.id = pid
        self.name = name
        self.price = price


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity


# --------- Product List (Store Inventory) ---------
products = [
    Product(1, "Smartphone", 25000),
    Product(2, "Laptop", 60000),
    Product(3, "Headphones", 3000),
    Product(4, "T-Shirt", 800),
    Product(5, "Book", 500)
]

# --------- Cart (Array/List of CartItem) ---------
cart = []


def show_products():
    print("\n===== Available Products =====")
    for p in products:
        print(f"ID: {p.id} | {p.name} | Price: Rs. {p.price}")


def find_product_by_id(pid):
    for p in products:
        if p.id == pid:
            return p
    return None


def add_to_cart():
    show_products()
    try:
        pid = int(input("\nEnter Product ID to add to cart (0 to stop adding): "))
    except ValueError:
        print("Invalid input.")
        return True

    if pid == 0:
        return False  # stop adding

    product = find_product_by_id(pid)
    if product is None:
        print("Invalid product ID.")
        return True

    try:
        qty = int(input("Enter quantity: "))
    except ValueError:
        print("Invalid quantity.")
        return True

    if qty <= 0:
        print("Quantity must be positive.")
        return True

    # check if item already in cart -> increase quantity
    for item in cart:
        if item.product.id == product.id:
            item.quantity += qty
            break
    else:
        cart.append(CartItem(product, qty))

    print(f"{qty} x {product.name} added to cart.")
    return True


def checkout():
    if not cart:
        print("\nYour cart is empty. Nothing to checkout.")
        return

    print("\n===== ORDER SUMMARY (Ordered List of Items) =====")
    total = 0
    for idx, item in enumerate(cart, start=1):
        line_total = item.product.price * item.quantity
        total += line_total
        print(f"{idx}. {item.product.name} "
              f"| Quantity: {item.quantity} "
              f"| Unit Price: Rs. {item.product.price} "
              f"| Line Total: Rs. {line_total}")

    print("\nGrand Total: Rs.", total)
    print("Thank you for shopping!")


# --------- Main Flow ---------
print("=== Simple E-Commerce Cart & Checkout Program ===")

while True:
    print("\n1. Add to Cart")
    print("2. Checkout and Exit")
    choice = input("Enter choice (1 or 2): ")

    if choice == "1":
        keep_adding = True
        while keep_adding:
            keep_adding = add_to_cart()
    elif choice == "2":
        checkout()
        break
    else:
        print("Invalid choice. Please enter 1 or 2.")
