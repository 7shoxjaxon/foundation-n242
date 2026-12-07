class Cars:
    def __init__(self, model:str, name:str, price:int):
        self.model = model
        self.name = name
        self.price = price
    def __str__(self):
        return f"Model: {self.model}\nName: {self.name}\nNarx: {self.price}"
    @property
    def narx(self):
        return self.price
    @narx.setter
    def narx(self, sum):
        if self.price - sum < 0:
            return None
        self.price += sum
        return self.price

car = Cars("Porsche", "911", 350000)

print(car.narx)
car.narx = 50000
print(car.narx)