class Product:
    def __init__(self, name: str, price: float, quantity: int) -> None: 
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def product_description(self) -> None:
        """Metod za prikaz informacija o proizvodu"""
        print(f"Ime proizvoda: {self.name}, cena: {self.price}, kolicina: {self.quantity}")
        
    def update_product_quantity(self, prodata_kolicina: int) -> int | str:
        """Metod za azuriranje kolicine proizvoda"""
        if prodata_kolicina > 0 and prodata_kolicina <= self.quantity:
            self.quantity -= prodata_kolicina  
            return self.quantity
        elif prodata_kolicina > self.quantity:
            print(f"Nemate dovoljnu kolicinu proizvoda {self.name} na zalihama")
            return"transakcija nije uspela"
        elif prodata_kolicina <= 0:
            print("Prodata kolicina mora biti veca od nule")
            return "transakcija nije uspela"
