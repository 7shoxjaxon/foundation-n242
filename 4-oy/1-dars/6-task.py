class CAR:
    def __init__(self, id, brand, model, price, mileage, fuel:int):
        self.id = id
        self.brand = brand
        self.model = model
        self.price = price
        self.mileage = mileage
        self.fuel = fuel
    def get_id(self):
        return self.id
    def get_brand(self):
        return self.brand
    def get_model(self):
        return self.model
    def get_price(self):
        return self.price
    def get_mileage(self):
        return self.mileage
    def get_fuel(self):
        return self.fuel
    def drive(self, distance):
        return self.get_fuel == self.fuel - distance * 0.1
    def refuel(self, amount):
        return self.fuel+amount
    def car_info(self):
        return f"Car[id={self.id}, brand={self.brand}, model={self.model}, price={self.price}, mileage={self.mileage}, fuel={self.fuel}]"

car = CAR(1,"Porsche","911","350000$","100km",10)
print(car.car_info())
car.drive(5)
print(car.car_info())
