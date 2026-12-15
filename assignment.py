# All attributes must be PRIVATE: self.__Name
# Each exercise is a separate class. Write each class under its comment.


# Exercise 1
class Player:
    def __init__(self, pName):
        self.__Name = pName       # STRING
        self.__Score = 0          # INTEGER

    def GetName(self):
        return self.__Name

    def GetScore(self):
        return self.__Score

    def AddPoints(self, pPoints):
        self.__Score = self.__Score + pPoints

# Exercise 2
class Product:
    def __init__(self, pName, pPrice, pStock):
        self.__Name = pName       # STRING
        self.__Price = pPrice     # REAL
        self.__Stock = pStock     # INTEGER

    def GetName(self):
        return self.__Name

    def GetPrice(self):
        return self.__Price

    def GetStock(self):
        return self.__Stock

    def SetPrice(self, pPrice):
        if pPrice > 0:
            self.__Price = pPrice
            return True
        else:
            return False

    def SetStock(self, pStock):
        if pStock >= 0:
            self.__Stock = pStock
            return True
        else:
            return False
# Exercise 3
class User:
    def __init__(self, pUsername, pPassword):
        # Write your code here
        pass

# Exercise 4
class Clock:
    def __init__(self):
        # Write your code here
        pass
