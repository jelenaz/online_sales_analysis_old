from product import Product
from product_manager import ProductManager
from cart import Cart

product1 = Product("pear", 1200, 3)  # instanciranje klase Product
product2 = Product("mango", 900, 5)   # instanciranje klase Product
product3 = Product("kiwi", 400, 4)
product4 = Product("coconut", 500, 5)

manager1 = ProductManager()        # instanciranje klase ProductManager
manager1.add_product(product1)     # dodavanje proizvoda1
manager1.add_product(product2)     # dodavanje proizvoda1
manager1.add_product(product3)     # dodavanje proizvoda3
manager1.add_product(product4)
manager1.show_all_products()      # prikaz svih proizovoda
value = manager1.total_value()    # racuna ukupnu vrednost inventara
print(f"Ukupna vrednost inventara je {value}")  # prikaz ukupne vrednosti inventara
manager1.remove_product("kiwi")   # uklanja proizvod "kiwi" i ispisuje dosputpne proizvode

cart1 = Cart()
cart1.add_product_cart(product2)   # dodaje proizvod
cart1.add_product_cart(product3)   # dodaje proizvod
cart1.add_product_cart(product4)   # dodaje proizvod
cart1.cart_items()                 # ispisuje proizvode u korpi
cart_value = cart1.total_cart_value()  # racuna vrednost korpe
print(f"Ukupna suma za naplatu: {cart_value}")  # ispisuje ukupnu vrednost korpe