class BOOKS:
    def __init__(self, id, title, author, price, quantity):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.quantity = quantity
    def get_id(self):
        return self.id
    def get_title(self):
        return self.title
    def get_author(self):
        return self.author
    def get_price(self):
        return self.price
    def get_quantity(self):
        return self.quantity
    def set_price(self, new_price):
        self.price = new_price
    def to_string(self):
        return f"Book[ Id= {self.id}, Title= {self.title}, Author= {self.author}, Price = {self.price}, Quantity= {self.quantity}]"

kitob = BOOKS(1,"Xamza","Alisher Navoiy",75000,10)

print(kitob.to_string())
kitob.set_price(100000)
print(kitob.to_string())