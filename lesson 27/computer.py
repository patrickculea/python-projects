class computer():
    def __init__(self):
        self.__maxprice = 900
    def sell(self):
        print(f"The current selling price of the computer is {self.__maxprice}")
    def setmaxprice(self,price):
        self.__maxprice = price

c = computer()
c.__maxprice = 1000
c.sell()
c.setmaxprice(1000)
c.sell()
