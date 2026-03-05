from product import Product

class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        if isinstance(product, Product):
            self.products.append(product)
        else:
            print("Greška: Možete dodati samo objekte klase Product.")
            
    # NOVI METOD: Brisanje proizvoda po imenu
    def remove_product(self, product_name):
        initial_count = len(self.products)
        self.products = [p for p in self.products if p.name != product_name]
        
        if len(self.products) < initial_count:
            print(f"Proizvod '{product_name}' je uspešno uklonjen.")
        else:
            print(f"Proizvod '{product_name}' nije pronađen.")

    def display_all_products(self):
        if not self.products:
            print("Inventar je prazan.")
        else:
            print("--- Lista svih proizvoda ---")
            for product in self.products:
                product.display_info()

    def total_inventory_value(self):
        total = sum(p.price * p.quantity for p in self.products)
        return total
    