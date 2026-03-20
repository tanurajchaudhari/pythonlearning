#Numeric datatypes
empid=20
print(empid)
print(type(empid))

print("============================");
	
#float datatypes
price=75.50
print(price)
print(type(price))

print("============================");
#complex Number

ComplexNumber =10+5j
print(ComplexNumber);
print(type(ComplexNumber));

print("============================");
#boolean

data1=True
data2=False
print(data1)
print(data2)

print(type(data1))
print(type(data2))

x=15
y=20
print(x==y)
ans =data1+data2
print(ans)
ans1=0
print(ans1)
print("============================");
#Sequence type

# 1.String
# Way-1
friend1="Tanuraj"
print(friend1)
print(type(friend1))

#Way - 2
friend2= 'Tanuraj'
print(friend2)
print(type(friend2))

# Way -3
friend3='''Tanuraj'''
print(friend3)
print(type(friend3))

# 2. List
#List is a collection of items.
#List can store different datatypes (integer,string ,float ,even other  lists).
#List  are ordered (items have an index starting from 0).
#List are mutable 


progLang=["C","CPP","Java",'Python']
print(progLang)
ListData=[18,7,45,1,18,"Virat","MSD","Rohit","KLRahul",45.50,408,20.5]
print(ListData)

empList=[18,"Ashish",25.5,11,"Kanha",35.5]
print(empList)
print(type(empList))
empList[4]="Rahul"
print(empList)

#Tuple
#tuple is a collection of items, like list 
#Ordered element  have fixed index
#tuple is immutable 
#Can store different datatypes 



empTuple=(18,"Ashish",25.5,11,"Kanha",35.5)
print(empTuple)
print(type(empTuple))
#empTuple[4]="Tanuraj"      #error:- we cant update the tuple 
print(empTuple)

#4.Range
x=range(21,51)
print(x)
print(type(x))

for i in x:
   print(i)

# None Type
x=None
print(x)
print(type(x))

# set
#A set is  a collection  of unique items
#unordered- element have no fixed positon
#Unindexed-ypou cant access  it by indexed becasuse it use map to store set element 
#set is mutable 

setData={10,10,20,15,20,55}
print(setData)
#setData[1]=70    #error : - set does not have indexing  , so it cant  access through index 
print(setData)

#Dictionary
player={7:"MAhi",18:"Virat",45:"Rohit"}
print(player)
print(type(player))

