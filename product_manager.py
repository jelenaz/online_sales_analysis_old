from product import Product

class ProductManager:
    def __init__(self) -> None:
        self.products: list[Product] = []
        
    def add_product(self, product):
        """Dodaje proizvod u listu proizvoda"""
        self.products.append(product)
        return self.products   
    
    def show_all_products(self):
        """Prikazuje sve proizvode"""
        for product in self.products:
            product.product_description()

        
    def total_value(self):
        """Prikazuje ukupne vrednosti svih proizvoda"""
        total_value = 0 
        for product in self.products:
            total_value += product.price*product.quantity
        print(f"Ukupna vrednost svih proizvoda je: {total_value}")



