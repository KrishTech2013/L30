class computer:
    def __init__ (self):
        self.__maxprice = 900
    def sell(self):
        print("Max price is {}".format(self.__maxprice))
    def setmaxprice(self, price):
        self.__maxprice = price



C = computer()
C.sell()
C.__maxprice = 1000
C.sell()
C.setmaxprice(1000)
C.sell()