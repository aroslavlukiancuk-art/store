
class Product:
    def __init__(self, name="Product", cilcist=0, price=1):
        self.name = name
        self.cilcist = cilcist
        self.price = price



class Milk(Product):
    def __init__(self, name="Product", cilcist=0, price=1):
        super().__init__(name, cilcist, price)

    def __str__(self):
        return f"Продукт: {self.name}\nКількість: {self.cilcist}\nЦіна: {self.price}"


class Bread(Product):
    def __init__(self, name="Product", cilcist=0, price=1):
        super().__init__(name, cilcist, price)

    def __str__(self):
        return f"Продукт: {self.name}\nКількість: {self.cilcist}\nЦіна: {self.price}"

class Egg(Product):
    def __init__(self, name="Product", cilcist=0, price=1):
        super().__init__(name, cilcist, price)

    def __str__(self):
        return f"Продукт: {self.name}\nКількість: {self.cilcist}\nЦіна: {self.price}"


class Candy(Product):
    def __init__(self, name="Product", cilcist=0, price=1):
        super().__init__(name, cilcist, price)

    def __str__(self):
        return f"Продукт: {self.name}\nКількість: {self.cilcist}\nЦіна: {self.price}"