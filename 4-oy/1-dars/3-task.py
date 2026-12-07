class TIME:
    def __init__(self, hour:int, minute:int, secund:int):
        self.hour = hour
        self.minute = minute
        self.secund = secund
    def get_hour(self):
        return self.hour
    def get_minute(self):
        return self.minute
    def get_secund(self):
        return self.secund
    def set_hour(self, hour:int):
        self.hour = hour
    def set_minute(self, minute:int):
        self.minute = minute
    def set_secund(self, secund:int):
        self.secund = secund
    def time_info(self):
        return f"{self.hour:02d}:{self.minute:02d}:{self.secund:02d}"
    def set_time(self, hour: int, minute: int, secund: int):
        self.hour = hour
        self.minute = minute
        self.secund = secund
    def next_second(self):
        self.secund += 1

        if self.secund == 60:
            self.secund = 0
            self.minute += 1

        if self.minute == 60:
            self.minute = 0
            self.hour += 1

        if self.hour == 24:
            self.hour = 0

        return self
    def previous_second(self):
        self.secund -= 1

        if self.secund == -1:
            self.secund = 59
            self.minute -= 1

        if self.minute == -1:
            self.minute = 59
            self.hour -= 1

        if self.hour == -1:
            self.hour = 23

        return self

hozr = TIME(23, 59, 59)

print(hozr.time_info())
print(hozr.next_second().time_info())
print(hozr.previous_second().time_info())