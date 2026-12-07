class Market:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.products = {}
        self.balance = 0

    def add_product(self, product, price, quantity):
        self.products[product] = {
            "price": price,
            "quantity": quantity
        }

    def get_products_info(self):
        text = ""

        for product, info in self.products.items():
            text += (
                f"{product} - {info['price']} so'm, "
                f"{info['quantity']} dona\n"
            )

        return text

    def sell(self, product, quantity):
        jami = self.products[product]["price"] * quantity
        self.products[product]["quantity"] -= quantity
        self.balance += jami

        return f"{quantity} dona {product} sotildi. Jami: {jami} so'm"

    def remove_product(self, product):
        del self.products[product]
        return f"{product} mahsuloti o'chirildi."


bozor = Market("Supermarket", "Toshkent, O'zbekiston")

bozor.add_product("Olma", 5000, 10)
bozor.add_product("Banan", 7000, 5)

print(bozor.get_products_info())
print(bozor.sell("Olma", 3))
print("Balans:", bozor.balance, "so'm")

print(bozor.remove_product("Banan"))
print(bozor.get_products_info())