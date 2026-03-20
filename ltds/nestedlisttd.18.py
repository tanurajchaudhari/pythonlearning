#nested list
'''
lang=["cpp","Java","python",["Go","Rust","Dart"]]
print(lang)
print(lang[3][1])
'''


#Shallow copy and deep copy
'''
lang=["cpp","Java","python",["Go","Rust","Dart"]]
newlist=lang.copy()
print(lang)
print(newlist)
#print(id(lang)==id(newlist))
#print(id(lang[3][1])==id(newlist[3][1]))
'''
'''
import copy as cp;
ol=[10,20,[30,40,50]]
sl=cp.copy(ol);
dl=cp.deepcopy(ol);

print("ol list ",ol," id of ol is ",id(ol))
print("sl list ",sl,"id of sl ",id(sl))
print("sl list ",dl," id of dl ",id(dl))



print("id of ol[0] :- ",id(ol[0]),"id of sl[o] ",id(sl[0]),"id of dl:- ",id(dl[0]))
ol[0]=999;
ol[2][1]='CCC'


print("ol list ",ol," id of ol is ",id(ol))
print("sl list ",sl,"id of sl ",id(sl))
print("sl list ",dl," id of dl ",id(dl))
'''
'''
ol[2][2]=5656

print("ol list ",ol," id of ol is ",id(ol))
print("sl list ",sl,"id of sl ",id(sl))
print("sl list ",dl," id of dl ",id(dl))
'''

'''
lang[3][1]="Javascript"
print(lang)
print(newlist)

lang=["cpp","Java","python",["Go","Rust","Dart"]]
newlist=lang.copy()

print(lang)
print(newlist)

print(lang)==id(newlist)
'''
'''
import copy as cp
lang=["cpp","Java","python",["Go","Rust","Dart"]]
newlist=cp.deepcopy(lang)
print(lang)
print(newlist)
lang [3][1]="javascripts"
print(lang)
print(newlist)
'''

'''
#tuple
lang=("cpp","Java",("Python","js","dart",),10.5,20,30,40)
print(lang)
print(type(lang))
lang[3]="Go"  #typeerror
print(lang)
'''
#Dictionary
'''
player={}
print(type(player))

player1={45:"Rohit",77:"Shubmun",18:"Virat",1:"KlRahul"}
print(player1)
print(type(player1))

player2=dict({45:"Rohit",77:"Shubmun",18:"Virat",1:"KlRahul"})
print(player2)
print(type(player2))
'''
'''
player1={45:"Rohit",77:"Shubmun",18:"Virat",1:"KlRahul","next to bat":{96:"Shreyas",63:"SKY",8:"Jaddu"}}
print(player1)
print(player1[18])

#print(player1(33))  # error
print(player1["next to bat"][63])

player1[77]="XYZ"
player1[100]="Virat kohli"
print(player1)
player1["next to bat"][8]="Ravidra"
print(player1)
'''

#methods 
player1={45:"Rohit",77:"Shubham",18:"Virat",1:"KLRahul",96:"Shreyas",8:"Jaddu"}
print(player1)
'''
#get
print(player1.get(18))

#item
item_data=player1.items()
print(item_data)
player1[18]="anushka"
print(item_data)
for key,value in item_data:
    print(key,":",value)

#keys
print(player1.keys())
print(player1.values())

#pop
player1.popitem()
print(player1)
player1.pop(18)
print(player1)

#clear
#player1.clear()
print(player1)

#copy
newData=player1.copy()
print(player1)
print(newData)
player1[18]="kohli"
print(player1)
print(newData)

#update
print(player1)
newData={63:"surya",33:"Hardik"}
player1.update(newData)
print(player1)


#setdefault
## it checks key present or not  if present then  value will ber returns else  add that defaullt key and  avllue and that value is return
val=player1.setdefault(7,"ms")
print(player1)
print(val)

'''
#from keys
lang={"Reactjs","flutter","Springboot"}
teacher="Shahsi"
print(player1.fromkeys(lang))

print(player1.fromkeys(lang,teacher))

