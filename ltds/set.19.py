'''
setData1=set()
print(setData1)
setData1={1,2,3,4,5}
print(setData1)

setData3={0,1,"A",10.5,True,False}
print(setData3)

setData4={"Ashish","Kanha","Badhe","Rahul"}
print(setData4)

setData5=set([10,20,10,30,40])
print(setData5)

#setData6=set(10,20,30,40)    # error set required only one arguments  u gave 4
#print(setData6)
#setData7=set(10)
#print(setData7)      # int is not iterable object , that means set required iterable objects 

setData8=set("Shashi")
print(setData8)


#>>>>>>>>>>>>>>>>>>> access and add
#setData1={1,2,3,4}
#print(setData1[2])
'''
'''
setData1=set()
#setData1[2]=50
print(setData1)    # set data does not  support item assignment

setData1.add(6)
print(setData1)

setData2=frozenset([1,2,3,4,5]) # frozenset is a regular set but it is immutable 

print(setData2)
#setData2.add(6)
#print(setData2)
'''

#Methods  of set

#Add
setData={1,2,3,4}
setData.add(10);
print(setData)

#copy
setData2=setData.copy();
print(setData)
print(setData2)

#difference
setData1={1,2,3,4}
setData2={3,4,5,6}
setData3=setData1.difference(setData2)
print(setData3)

setData4=setData1-setData2
print(setData4)


#difference update
#setData1.difference_update(setData2)
print(setData1)
print(setData2)
print ("==================")

#Discard

setData1.discard(3)
print(setData1)



#intersection
setData1={1,2,3,4}
setData2={3,4,5,6}

setData5=setData1.intersection(setData2)
print(setData5)

#intersection_update
#setData1.intersection_update(setData2)
print(setData1)

#isdisjoint
print(setData1.isdisjoint(setData2))


#issubset
setData1={1,2,3,4}
setData2={3,4,5,6,1,2}
print(setData1.issubset(setData2))

#issuperset
print(setData2.issuperset(setData1))


#Symmetric_difference 
setData3=setData1.symmetric_difference(setData2)
print(setData3)
print("===========")
#symmetric_difference_update
#setData1.symmetric_difference_update(setData2)
print(setData1)
print(setData2)


#union
setData3=setData1.union(setData2)
print(setData1)
print(setData2)
print(setData3)

print("======")

#update
print(setData1)
print(setData2)
setData1.update(setData2)
print(setData1)
print(setData2)
print("====")
#pop
setData1={1,2,3,4,5,6}
setData1.pop()
print(setData1)

#remove
setData1.remove(2)
print(setData1)

