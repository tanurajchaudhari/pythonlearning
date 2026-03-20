'''
print("Start code")
try:
     num1=int(input("Enter  value for num 1: "))
     num2=int(input("Enter  value for num 2: "))
except ValueError as err:
    print("Exception handle")
print(num1+num2)
print("End code")
'''
'''
list=[10,"Kanha",20,"Rahul",30]
try:
    index1=int(input("Enter value for index"))
    print(list[index1])
    index2=int(input("Enter value for index"))
    print(list[index2])
    add=list[index1]+list[index2]
except ValueError:
    print("Value error   handled")
except IndexError:
    print("Index error Hnadled")
except TypeError:
    print("TypeError handled")
else:
    print(add)
print("End code")

'''
### Raise Exception  ####### 
'''
def voting(name,age):
    if age<18:
        raise ValueError("Not eligible for voting")
    else:
        print("Thanks for Voting")
print("Start Code ")
name=input("Enter Your name :- ")
try:
    age=int(input("Enter your age :- "))
except ValueError:
    print("Proper integerer value add please")
voting(name,age)
print("End Code")

'''


'''
def voting(name,age):
    if age<18:
        raise ValueError("Not eligible for voting")
    else:
        print("Thanks for Voting")

print("Start Code ")
name=input("Enter Your name :- ")
try:
    age=int(input("Enter your age :- "))
except ValueError:
    print("Proper integerer value add please")


try:
    voting(name,age)
except ValueError:
    print("Exception handled ")
print("End code")


'''
'''
def voting(name,age):
    if age<18:
        raise ValueError("Not eligible for voting")
    else:
        print("Thanks for Voting")

print("Start Code ")
name=input("Enter Your name :- ")
try:
    age=int(input("Enter your age :- "))
except ValueError:
    print("Proper integerer value add please")
    age=int(input("Enter your age"))


try:
    voting(name,age)
except ValueError  as err:
    print("Exception handled ",err)
print("End code")
'''

#>>>>>>>>>>>>>>>>>>.... USER DEFINED EXCEPTION  >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>.


'''
class VotingError(Exception):
    def __init__(self,msg):
        super().__init__(msg)
       # print(msg)
        self.msg=msg

def voting(name,age):
    if age<18:
        raise VotingError("Not eligible for voting")
    else:
        print("Thanks for voting")

print("Start Code ")
name=input("Enter your name ")
try:
    age=int(input("Enter your age "))
except ValueError:
    print("Enetr integer value")
    age=int(input("Enter your age "))
try:
    voting(name,age)
except VotingError as err:
    #print(err)
    print(err.msg)
print("End Code")
'''












