#code 1
'''
class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("IN Constructor")
        self.jerNo=jerNo
        self.pName=pName
    def playerInfo(self):
        print(self.jerNo)
        print(self.pName)
        print(self.teamName)
cric1=Player(18,"Virat")
cric2=Player(45,"Rohit")
cric1.playerInfo()
cric2.playerInfo()
'''
#code2
'''
class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("IN Constructor")
        self.jerNo=jerNo
        self.pName=pName
    def playerInfo(self):
        print(self.jerNo)
        print(self.pName)
        print(self.teamName)
cric1=Player(18,"Virat")
cric2=Player(45,"Rohit")
cric1.playerInfo()
cric2.playerInfo()

Player.teamName="Bharat"
cric1.playerInfo()
cric2.playerInfo()

'''
'''
#code3

class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("IN Constructor")
        self.jerNo=jerNo
        self.pName=pName
    def playerInfo(self):
        print(self.jerNo)
        print(self.pName)
        print(self.teamName)
cric1=Player(18,"Virat")
cric2=Player(45,"Rohit")
Player.playerInfo()
'''


#code4
'''
class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("IN Constructor")
        self.jerNo=jerNo
        self.pName=pName
    @classmethod
    def playerInfo(self):
       # print(self.teamName)
        #print(self.jerNo)
        #print(self.pName)
        #print(self.teamName)
        pass
cric1=Player(18,"Virat")
cric2=Player(45,"Rohit")
Player.playerInfo()
'''


'''
#code 5

class Player:
    
    teamName="India"
    def __init__(self,jerNo,pName):
        print("IN Constructor")
        self.jerNo=jerNo
        self.pName=pName
    @classmethod
    def playerInfo(cls):
        print(cls)
        print(id(cls))
       # print(self.jerNo)
        #print(self.pName)
        #print(self.teamName)
cric1=Player(18,"Virat")
cric2=Player(45,"Rohit")
Player.playerInfo()
print(Player)
print(id(Player))
'''

#code 6
'''
class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("In constructor")
        self.jerNo=jerNo
        self.pName=pName
    @classmethod
    def playerInfo(cls):
        #print(self.jerNo)
        #print(self.pName)
        print(self.teamName)


cric1=Player(18,"Virat")
cric2=Player(66,"Tanuraj")
#Player.playerInfo()
cric1.playerInfo()
'''

#code7
'''
class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("In constructor")
        self.jerNo=jerNo
        self.pName=pName
    @classmethod
    def playerInfo(cls):
        print(cls.jerNo)
        print(cls.pName)
        print(cls.teamName)


cric1=Player(18,"Virat")
cric2=Player(66,"Tanuraj")
#Player.playerInfo()
cric1.playerInfo()
'''


#code 8
'''
class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("In constructor")
        self.jerNo=jerNo
        self.pName=pName
    @classmethod
    def playerInfo(cls):
        #print(self.jerNo)
        #print(self.pName)
        print(self.teamName)


cric1=Player(18,"Virat")
cric2=Player(66,"Tanuraj")
Player.playerInfo()
cric1.playerInfo()       
'''

#code 9
'''
class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("In constructor")
        self.jerNo=jerNo
        self.pName=pName
    @classmethod
    def playerInfo(cls):

        print(cls.teamName)


cric1=Player(18,"Virat")
cric2=Player(66,"Tanuraj")
Player.playerInfo()
'''
'''
#code 10

class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("In constructor")
        self.jerNo=jerNo
        self.pName=pName
    @classmethod
    def playerInfo():
        
        print(teamName)
 

cric1=Player(18,"Virat")
cric2=Player(66,"Tanuraj")
Player.playerInfo()
'''

#code 11

class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("In constructor")
        self.jerNo=jerNo
        self.pName=pName
    @staticmethod
    def playerInfo():
      print(Player.teamName)


cric1=Player(18,"Virat")
cric2=Player(66,"Tanuraj")
Player.playerInfo()

'''
#code 12
class Player:
    teamName="India"
    def __init__(self,jerNo,pName):
        print("IN Consructor")
        self.jerNo=jerNo
        self.pName=pName
    @staticmethod
    def playerInfo():
        print(Player.teamName)
cric1=Player(22,"Bhushan")
cric2=Player(44,"munna")
Player.playerInfo()
cric1.playerInfo()
'''












