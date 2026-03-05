import random
from product import Product
from product_manager import ProductManager
from cart import Cart


def main():
    # Kreiranje instance menadžera
    manager = ProductManager()

    # Dodavanje nekoliko proizvoda
    manager.add_product(Product("Laptop", 85000.00, 5))
    manager.add_product(Product("Miš", 2500.50, 20))
    manager.add_product(Product("Tastatura", 4200.00, 12))
    manager.add_product(Product("Monitor", 250.00, 7))
    manager.add_product(Product("Slušalice", 80.00, 15))

    # Kreiranje korpe
    customer_cart = Cart()

    # Slučajni odabir 3 proizvoda iz ProductManager-a
    if len(manager.products) >= 3:
        random_products = random.sample(manager.products, 3)
        for p in random_products:
            customer_cart.add_to_cart(p)

    # Prikaz sadržaja i naplata
    print("\n--- Vaš Račun ---")
    customer_cart.display_cart()
    print(f"Ukupno za naplatu: {customer_cart.calculate_total():.2f}")

if __name__ == "__main__":
    main()
    