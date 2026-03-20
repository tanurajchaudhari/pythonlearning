#Numeric datatypes
empid=20
print(empid)
print(type(empid))


#float datatypes
price=75.50
print(price)
print(type(price))

#complex Number

ComplexNumber =10+5j
print(ComplexNumber);
print(type(ComplexNumber));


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
empTuple=(18,"Ashish",25.5,11,"Kanha",35.5)
print(empTuple)
print(type(empTuple))
#empTuple[4]="Tanuraj"      #error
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
setData={10,10,20,15,20,55}
print(setData)
#setData[1]=70    #error
print(setData)

#Dictionary
player={7:"MAhi",18:"Virat",45:"Rohit"}
print(player)
print(type(player))

