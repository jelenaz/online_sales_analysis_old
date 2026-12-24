from product import Product
from product_manager import ProductManager

product1 = Product("pear", 1200, 3)  #instanciranje klase Product
product2 = Product("mango", 900, 5)   #instanciranje klase Product
manager1 = ProductManager()          #instanciranje klase ProductManager
manager1.add_product(product1)     #dodavanje proizvoda1
manager1.add_product(product2)    #dodavanje proizvoda2
manager1.show_all_products()      #prikaz svih proizovoda
manager1.total_value()            #prikaz ukupne vrednosti inventara
