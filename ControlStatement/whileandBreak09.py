'''
x=int(input("Enter the value of x : "))
while(x>0):
    print(x)
    x=x-1
'''
'''
x=10
while(x>0):
    print(x)
    x=x-1;
    if(x==5):
        x=0

'''

PlayerList=["Rohit","Shashi","Virat","Ayyer","KLRahul"]
'''
for player in PlayerList:
    print(player)

'''
#break Statement
#else suite
'''
PlayerName=input("Enter the  Player Name : - ")
for player in PlayerList:
    if(PlayerName==player):
        print(PlayerName,"Present in list")
        break
    print("Chala is not present ")
'''
'''
PlayerName=input("Enter the  Player Name : - ")
for player in PlayerList:
    if(PlayerName==player):
        print(PlayerName,"Present in list")
        break
else:
    print(PlayerName, "is not present in List ")
'''



'''
x=int(input("Enter the  Value for x : "))
x=15

for i in range(2,x+1,2):
    print(i,end=" ")
print()

'''

'''
x=10
#   1*3*5*7*9*
for i in range(1,x+1,2):
    print(i,end="*")
print()
'''
'''
x=10
for i in range(1,x+1):
    if(i%2==1):
        print(i,end=" ")
    else:
        print("*",end=" ")

print()
'''
'''
y=50
for i in range(5,y+1,5):
    if(i%2==0):
        print("*",end=" ")
    else:
        print(i,end=" ")

print()

'''
'''
y=50
for i in range(5,y+1,5):
    if(i%2==0):
        print("*",end=" ")
    else:
        print(i,end=" ")

print()

'''






