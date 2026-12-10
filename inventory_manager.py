class InventoryManager:

    def __init__(self):

        self.products = []

    def add_product(self, name, quantity):

        self.products.append({
            "name": name,
            "quantity": quantity
        })

    def remove_out_of_stock(self):

        for product in self.products:

            if product["quantity"] == 0:

                self.products.remove(product)

    def get_products(self):

        return self.products


if __name__ == "__main__":

    inventory = InventoryManager()

    inventory.add_product("Laptop", 0)
    inventory.add_product("Mouse", 0)
    inventory.add_product("Keyboard", 10)
    inventory.add_product("Monitor", 0)
    inventory.add_product("Headphones", 5)

    print("Before cleanup:")
    print(inventory.get_products())

    inventory.remove_out_of_stock()

    print("\nAfter cleanup:")
    print(inventory.get_products())
