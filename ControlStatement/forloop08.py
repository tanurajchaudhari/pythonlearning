'''
num =int (input("Enter the number "))
num*=num
print(num)
if(num%2==0):
    print("{} is even".format(num))
else:
    print("{} is odd".format(num))

'''

for i in range(1,5):
    print(i)
print("+++++++++++++++++++++++++++++++")
for i in range(1,15,3):
    print(i)


print("+++++++++++++++++++++++++++++++")


x=int(input("Enter the value for x : "))
y=int(input("Enter the value for y : "))
for i in range(x,y+1):
    print(i)

for i in range(10,3,-2):
    print(i)


for i in range(x,y+1):
    if(i%2==0):
        print("{} is even ".format(i))
    else:
        print("{} is odd".format(i))


for i in range(x, y+1):
    if(i%4==0 and i%5==0):
        print("{} is divided by 4 and 5 also")



for i in range(1,5):
    print(i)
print(i)      # i is global variable set 

#======================================================
#   While loop 
i=1
while(i<5):
    print(i)
    i=i+1
print(i)


z=int (input("Enter the value"))
i=1
while(i<z+1):
    if(i%5==0):
        print(i)
    i=i+1





