# import array as arr
# import array
#from array import *
# Array functions 
'''
import array as arr
name=arr.array('u',['R','A','M'])
print(name)
for i in name:
    print(i)
'''
'''
#Methods in array
import array as arr
data=arr.array('i',[10,20,30,40,50])
print(data)

data.append(60)    #add the elemnt to array in the last
print(data)

print(data.buffer_info())   # return the tuple , in that addres of array where starts and  length of  array

print(data.count(30))      # give the count of args 

data.extend([70,80])
print(data)
'''
'''
import array as arr
ListData=[10,20,30,40]
print(ListData)

arrData=arr.array('i',[100,200,300,400])
print(arrData)

arrData.fromlist(ListData)
print(arrData)

print(arrData.index(400))

arrData.insert(4,500)
print(arrData)

arrData.pop()
print(arrData)

arrData.remove(100)
print(arrData)

arrData.reverse()
print(arrData)

coplist=arrData.tolist()
print(arrData)

print(coplist)

arrData.remove(10)
print(arrData)
'''

import array as arr
arrData=arr.array('i',[10,20,30,40,50])
for i in arrData[4:6:1]:
    print(i)
print(arrData[4])
#print(arrData[5])   #error :-  indexed outof range 
































