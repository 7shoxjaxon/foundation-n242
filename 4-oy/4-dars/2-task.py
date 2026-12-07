class Pharmacy:
    def __init__(self, pharmacy_name, pharmacy_address):
        self.__pharmacy_name = pharmacy_name
        self.__pharmacy_address = pharmacy_address
        self.__cash_balance = 0.0
        self.medicines = {}

    def check_medicine_stock(self, medicine):
        if medicine in self.medicines:
            return self.medicines[medicine]["quantity"]
        return 0

    def add_medicine(self, medicine, price, quantity):
        jami = self.check_medicine_stock(medicine) + quantity
        self.medicines[medicine] = {"price": price, "quantity": jami}
        print(f"{quantity} dona {medicine} dori qo'shildi.")

    def get_medicines_info(self):
        matn = "Dorixonada mavjud dori-darmonlar:"
        for nom, dori in self.medicines.items():
            matn += f"\n{nom} - {dori['price']} so'm, {dori['quantity']} dona"
        return matn

    def add_money(self, amount):
        self.__cash_balance += amount
        print(f"Hisobga {amount:g} so'm qo'shildi. Joriy balans: {self.__cash_balance:g} so'm")

    def sell_medicine(self, medicine, quantity):
        if self.check_medicine_stock(medicine) < quantity:
            print("Dori yetarli emas.")
            return
        dori = self.medicines[medicine]
        dori["quantity"] -= quantity
        jami = dori["price"] * quantity
        print(f"{quantity} dona {medicine} dori sotildi. Jami: {jami:g} so'm")
        self.add_money(jami)

    def remove_medicine(self, medicine):
        if medicine in self.medicines:
            del self.medicines[medicine]
            print(f"{medicine} dori o'chirildi.")

    def update_medicine_price(self, medicine, new_price):
        if medicine in self.medicines:
            self.medicines[medicine]["price"] = new_price
            print(f"{medicine} dori narxi yangilandi. Yangi narx: {new_price:g} so'm")

    def total_medicines_value(self):
        jami = sum(d["price"] * d["quantity"] for d in self.medicines.values())
        print(f"Dorixonadagi jami dorilar qiymati: {jami:g} so'm")
        return float(jami)

n = Pharmacy("Shifokor Dorixonasi", "Toshkent")

n.add_medicine("Parasetamol", 2000, 50)
n.add_medicine("Ibuprofen", 3000, 30)
print(n.get_medicines_info())

n.sell_medicine("Parasetamol", 10)
print(n.check_medicine_stock("Parasetamol")) 

n.remove_medicine("Ibuprofen")
n.update_medicine_price("Parasetamol", 2500)
n.total_medicines_value()
    