class Employee:
    def pay(self):
        pass


class Salary(Employee):
    def __init__(self, s):
        self.s = s

    def pay(self):
        return self.s


class Hourly(Employee):
    def __init__(self, h, r):
        self.h = h
        self.r = r

    def pay(self):
        return self.h * self.r


e1 = Salary(3000)
e2 = Hourly(160, 20)

print(e1.pay(), e2.pay())
