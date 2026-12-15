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
        self.__Username = pUsername    # STRING
        self.__Password = pPassword    # STRING

    def GetUsername(self):
        return self.__Username

    def CheckPassword(self, pAttempt):
        if pAttempt == self.__Password:
            return True
        else:
            return False

    def SetPassword(self, pOldPassword, pNewPassword):
        if pOldPassword == self.__Password and len(pNewPassword) >= 8:
            self.__Password = pNewPassword
            return True
        else:
            return False


# Exercise 4
class Clock:
    def __init__(self):
        self.__Hours = 0       # INTEGER
        self.__Minutes = 0     # INTEGER

    def SetTime(self, pHours, pMinutes):
        if pHours >= 0 and pHours <= 23 and pMinutes >= 0 and pMinutes <= 59:
            self.__Hours = pHours
            self.__Minutes = pMinutes
            return True
        else:
            return False

    def GetTime(self):
        if self.__Hours < 10:
            Hours = "0" + str(self.__Hours)
        else:
            Hours = str(self.__Hours)

        if self.__Minutes < 10:
            Minutes = "0" + str(self.__Minutes)
        else:
            Minutes = str(self.__Minutes)

        return Hours + ":" + Minutes

    def AddMinute(self):
        self.__Minutes = self.__Minutes + 1

        if self.__Minutes == 60:
            self.__Minutes = 0
            self.__Hours = self.__Hours + 1

        if self.__Hours == 24:
            self.__Hours = 0
