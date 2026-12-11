class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_total(self):
        return self.price * self.quantity


class Bill:
    def __init__(self, tax_rate=5):
        self.products = []
        self.tax_rate = tax_rate

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        subtotal = sum(product.get_total()
                       for product in self.products)

        tax = subtotal * self.tax_rate / 100
        grand_total = subtotal + tax

        return subtotal, tax, grand_total

    def display_bill(self):
        print("\n" + "=" * 65)
        print("                  CUSTOMER BILL")
        print("=" * 65)

        print(f"{'Product':<18}{'Price':>12}{'Quantity':>12}{'Total':>15}")
        print("-" * 65)

        for product in self.products:
            total = product.get_total()
            print(f"{product.name:<18}{product.price:>12.2f}"
                  f"{product.quantity:>12}{total:>15.2f}")

        print("-" * 65)

        subtotal, tax, grand_total = self.calculate_total()

        print(f"\nSubtotal:                 Rs. {subtotal:.2f}")
        print(f"Tax ({self.tax_rate}%):                Rs. {tax:.2f}")
        print("-" * 40)
        print(f"Grand Total:              Rs. {grand_total:.2f}")
        print("=" * 65)
        print("             Thank You for Shopping!")
        print("=" * 65)


# Main Program
bill = Bill(tax_rate=5)

print("===== BILLING SYSTEM =====")

n = int(input("Enter number of products: "))

for i in range(n):
    print(f"\nEnter details of Product {i + 1}")

    name = input("Product Name: ")
    price = float(input("Product Price: Rs. "))
    quantity = int(input("Product Quantity: "))

    product = Product(name, price, quantity)
    bill.add_product(product)

# Display Final Bill
bill.display_bill()