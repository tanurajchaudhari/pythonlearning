#List  literalsa
#List is  collection of ordered, mutable items  in python
#it can store different  types  of element  together(integer,string ,folat,other list also)
#List are dynamic - you  can add, remove, or change elements after  creation
#list iliterals means direct way of writing value in code 
# directly using  square brackets 
'''
batsman=["Rohit","Shubham","Virat","Shreyas","KlRahul"]
print(batsman)
'''
'''
batrun=["Rohit","47","Shubham","80","virat","117","397",7.9]
print(batrun)

employee=[{10,"ashish",1.5},{11,"kanha",1.75},{12,"Rahul",29}]
print(employee)
'''
'''
player=[{18:"Virat"},{45:"rohit"},{77:"Shubham"}]
print(player)
print(type(player))
print(type(player[0]))
'''

#List Constructor 
'''
player=list()
print(player)
print(type(player))
'''
'''
listData=[10,20,30,40,50]
batsman=list(listData)
print(batsman)
print(type(batsman))

'''

#comprehension data type
'''
normList=[num*num for num in range(1,11)]
print(normList)
print(type(normList))
'''

''' 
even_List=[num*num for num in range(1,11) if num%2==0]
print(even_List)
print(type(even_List))
'''

'''
odd_List=[num*num for num in range(1,11) if num%2==1]
print(odd_List)
print(type(odd_List))
'''

#Accessing element from List

player=["Rohit","Shubham","Virat","Shreyas","KlRahul"]
'''
print(player[0])
print(player[1])
#print(player[5])
print(player[-1])
print(player[-3])

'''

player=["Rohit","Shubham","Virat","Shreyas","KlRahul"]
'''
print(player)
print(player[2::])
print(player[2:4:2])
print(player[:5:3])
'''
'''
print(player[::3])
print(player[4:2:2])
print(player[4:2:-1])
'''
'''

print(player[-1:-5:])

print(player[-2:-4:-2])

print(player[-1::-1])

'''

#Methods from List Class
#1.append
#2.extend
#3.insert
'''
player=["Rohit","Shubham","virat","Shreyas","KlRahul"]
print(player)
player.append("Sky")
print(player)
player.extend(["Jadu","Bhumrah","Shami"])
print(player)
player.insert(3,"Hardik")
print(player)
'''

#Delete from list
#1.remove
#2.pop
#3.clear
player=["Rohit","Shubham","virat","Shreyas","KlRahul"]
print(player)
#player.remove()    #error:-  remove takes exactly one  args 
'''
player.remove("Shreyas")
print(player)
'
player.pop()
print(player)

player.pop(4)
print(player)

player.clear()

print(player)
'''

#method
#1.Count()
#2.index()
#3.reverse()
#4.sort()
#5.copy()
'''
player=["Rohit","Shubham","virat","Shreyas","KlRahul"]
print(player.count("virat"))
print(player.index("Shreyas"))
player.reverse()
print(player)
player.sort()
print(player)
batsman=player.copy()
print(batsman)
'''






















