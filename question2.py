class Product:

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def display_product(self):
        print("Name:", self.name)
        print("Price:", self.price)
        print("Stock:", self.stock)

    def sell(self, quantity):

        if quantity <= self.stock:

            self.stock = self.stock - quantity

            sale_amount = quantity * self.price

            return sale_amount

        else:
            print("Not enough stock available")
            return 0


products = []

num = int(input("How many products do you want to enter? "))

for i in range(num):

    name = input("Enter product name: ")
    price = float(input("Enter price: "))
    stock = int(input("Enter stock quantity: "))

    product = Product(name, price, stock)

    products.append(product)


total_sales = 0

while True:

    print("\nAvailable Products:")

    for product in products:
        print(product.name)

    product_name = input("\nEnter product to sell: ")

    for product in products:

        if product.name == product_name:

            quantity = int(input("Enter quantity to sell: "))

            total_sales = total_sales + product.sell(quantity)

    choice = input("Do you want to continue? (yes/no): ")

    if choice == "no":
        break


print("\nTotal Sales Amount:", total_sales)

print("\nRemaining Stock")

for product in products:
    product.display_product()
    print()