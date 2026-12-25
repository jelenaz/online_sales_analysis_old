from product import Product
from product_manager import ProductManager

class Cart:
    def __init__(self):
        self.products: list[Product] = []
        
    def add_product_cart(self,product: Product) -> list[Product]:
        """Dodaje proizvod u korpu proizvoda"""
        self.products.append(product)
        return self.products  
    
    def total_cart_value(self) -> None:
        """Prikazuje ukupne vrednosti svih proizvoda"""
        total_value = 0 
        for product in self.products:
            total_value += product.price*product.quantity
        return total_value
        
    def cart_items(self) -> None:
        """Prikazuje sve proizvode"""
        print("Vasa korpa sadrzi sledece proizvode: ")
        for product in self.products:
            name, price, quantity = product.product_description()
            print(f"Proizvod: {name}, cena: {price}, kolicina: {quantity}.")
