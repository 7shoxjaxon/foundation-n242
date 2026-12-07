class rectangle:
    def __init__(self, height, width):
        self.height = height
        self.width = width
    def get_height(self):
        return self.height
    def set_height(self, change):
        self.height = change
    def get_width(self):
        return self.height
    def set_width(self, change):
        self.width = change 
    def get_area(self):
        return self.height * self.width
    def get_perimetor(self):
        return (self.height + self.width) * 2
    def get_info(self):
        return f"Boyi: {self.height}\nEni: {self.width}\nYuzi: {self.get_area()}\nPerimetri: {self.get_perimetor()}"

tort_burchak = rectangle(5,2)
print(tort_burchak.get_info())
print("")
tort_burchak.set_height(4)
tort_burchak.set_width(6)
print(tort_burchak.get_info())