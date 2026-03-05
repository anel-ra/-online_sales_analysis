class Cart:
    def __init__(self):
        self.cart_items = []

    def add_to_cart(self, product):
        self.cart_items.append(product)
        print(f"Dodato u korpu: {product.name}")

    def calculate_total(self):
        return sum(item.price for item in self.cart_items)

    def display_cart(self):
        if not self.cart_items:
            print("Korpa je prazna.")
        else:
            print("Sadržaj korpe:")
            for item in self.cart_items:
                print(f"- {item.name}: {item.price:.2f}")