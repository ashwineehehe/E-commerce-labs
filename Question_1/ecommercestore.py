# Program: Create categories, add products, and display items with their categories

# -------- Category and Product Classes --------

class Category:
    def __init__(self, cid, name):
        self.id = cid
        self.name = name


class Product:
    def __init__(self, pid, name, category):
        self.id = pid
        self.name = name
        self.category = category


# -------- Main Program --------

categories = []
products = []

# Create Categories
n = int(input("How many categories do you want to create? "))

for i in range(1, n + 1):
    cname = input(f"Enter name for category {i}: ")
    categories.append(Category(i, cname))


# Add Products
m = int(input("\nHow many products do you want to add? "))

for i in range(1, m + 1):
    pname = input(f"\nEnter name for product {i}: ")

    print("Select category ID for this product:")
    for c in categories:
        print(f"{c.id}. {c.name}")

    cid = int(input("Enter category ID: "))

    # find selected category
    selected = next((c for c in categories if c.id == cid), None)

    if selected is None:
        print("Invalid category. Product skipped.")
    else:
        products.append(Product(i, pname, selected))


# Display Category List
print("\n===== Category List =====")
for c in categories:
    print(f"Category ID: {c.id} | Name: {c.name}")


# Display Products with Categories
print("\n===== Products with Categories =====")
for p in products:
    print(f"Product ID: {p.id} | Name: {p.name} | Category: {p.category.name}")
