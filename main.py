from product import Product
from product_manager import ProductManager

def main():
    # Kreiranje instance menadžera
    manager = ProductManager()

    # Dodavanje nekoliko proizvoda
    p1 = Product("Laptop", 85000.00, 5)
    p2 = Product("Miš", 2500.50, 20)
    p3 = Product("Tastatura", 4200.00, 12)

    manager.add_product(p1)
    manager.add_product(p2)
    manager.add_product(p3)

    # Prikaz proizvoda
    manager.display_all_products()

    # Prikaz ukupne vrednosti
    total_value = manager.total_inventory_value()
    print(f"\nUkupna vrednost inventara iznosi: {total_value:,.2f} RSD")

if __name__ == "__main__":
    main()
    