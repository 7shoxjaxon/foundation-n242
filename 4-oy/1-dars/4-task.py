class data:
    def __init__(self, day:int, month:int, year:int):
        self.day = day
        self.month = month
        self.year = year
    def get_day(self):
        return self.day
    def get_month(self):
        return self.month
    def get_year(self):
        return self.year
    def set_day(self, day:int):
        self.day = day
    def set_month(self, month:int):
        self.month = month
    def set_year(self, year:int):
        self.year = year
    def data_info(self):
        return f"{self.day:02d}:{self.month:02d}:{self.year:02d}"
    def set_data(self, day: int, month: int, year: int):
        self.day = day
        self.month = month
        self.year = year

bugun = data(27, 11, 2026)

print(bugun.data_info())