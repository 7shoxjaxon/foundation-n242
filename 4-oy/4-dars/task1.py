class Car:
    def __init__(self, brand):
        self.__brand = brand
        self.__speed = 0
    def get_brand(self):
        return self.__brand
    def get_speed(self):
        return self.__speed
    def accelerate(self, amount):
        if amount < 0:
            print("Xatolik: tezlanish miqdori manfiy bo'lishi mumkin emas")
            return self.__speed
        new_speed = self.__speed + amount
        if new_speed > 300:
            print("Xatolik 300 dan oshib ketdi")
            return self.__speed
        self.__speed = new_speed
        return self.__speed
    def brake(self, amount):
        if amount < 0:
            print("Xatolik: tormozlash miqdori manfiy bo'lishi mumkin emas")
            return self.__speed
        new_speed = self.__speed - amount
        if new_speed < 0:
            print("Xatolik tezlik manfiy bo'lib ketdi")
            return self.__speed
        self.__speed = new_speed
        return self.__speed

# Test
car = Car("BMW")
car.accelerate(100)   # speed: 100
car.accelerate(250)   # Xatolik! 300 dan oshib ketadi
car.brake(50)         # speed: 50
car.brake(100)        # Xatolik! Manfiy bo'lib ketadi
