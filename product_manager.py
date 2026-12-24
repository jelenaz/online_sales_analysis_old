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
    
    def remove_product(self,product_name:str):
        """Uklanja proizvod prema imenu"""
        for product in self.products:
            if product.name == product_name:
                self.products.remove(product)
                print(f"Uklonili ste proizvod {product_name} iz liste proizvoda")
                break
        else:
            print(f"Proizvod koji pokusavate da uklonite {product_name}, nije u listi proizvoda")
        print("Trenutno imate na raspolaganju:")
        self.show_all_products()
    



