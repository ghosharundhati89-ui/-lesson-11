class computer:

    def __init__(self):
        self.__maxprice = 500

    def sell(self):
        print("selling price:",(self.__maxprice))

    def setmaxprice(self,price):
        self.__maxprice = price
c = computer()
c.sell()

# chane the price 
c.__maxprice = 1000
c.sell()

#using setter function 
c.setmaxprice(1000)
c.sell()
