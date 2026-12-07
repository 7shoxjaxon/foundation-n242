from datetime import date, timedelta

class MyDate:
    MONTHS = ["Yanvar", "Fevral", "Mart", "Aprel", "May", "Iyun", "Iyul", "Avgust", "Sentabr", "Oktabr", "Noyabr", "Dekabr"]
    DAY_IN_MONTHS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    def __init__(self, day, month, year):
        self.setDate(day, month, year)

    def inLeapYear(self, year):
        return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
    def days_in_month(self,month, year):
        if month == 2 and self.inLeapYear(year):
            return 29
        return self.DAY_IN_MONTHS[month - 1]

    def isValidDate(self, day, month, year):
        for i in (day, month, year):
            if type(i) is not int:
                return False
            if not (1 <= month <=12 and 1<= year <=9999):
                return False
            return 1 <= day <= self.days_in_month(month, year)

    def setDate(self, day, month,year):
        if not self.isValidDate(day, month, year):
            raise ValueError("Noto'g'ri sana")
        self.__day, self.__month, self.__year = day, month, year

    def move_day(self, step):
        sana = date(self.__year, self.__month, self.__day)
        try:
            sana += timedelta(days=step)
        except OverflowError:
            raise ValueError("Yil 1 dan 9999 gacha bo'lishi kerak")
        self.setDate(sana.day, sana.month, sana.year)
        return self

    def nextDay(self):
        return self.move_day(1)

    def previousDay(self):
        return self.move_day(-1)

    def change_month(self, month, year):
        if month == 13:
            month, year = 1, year + 1
        elif month == 0:
            month, year = 12, year - 1
        day = min(self.__day, self.days_in_month(month, year))
        self.setDate(day, month, year)
        return self

    def nextMonth(self):
        return self.change_month(self.__month + 1, self.__year)

    def previousMonth(self):
        return self.change_month(self.__month - 1, self.__year)

    def nextYear(self):
        return self.change_month(self.__month, self.__year + 1)

    def previousYear(self):
        return self.change_month(self.__month, self.__year - 1)

    def __str__(self):
        return f"{self.__day}-{self.MONTHS[self.__month - 1]} {self.__year} yil"


sana = MyDate(28, 2, 2024)

print(sana.inLeapYear(2024)) 
print(sana.nextDay())       
print(sana.nextDay())     