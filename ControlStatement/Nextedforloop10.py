'''
for i in range(1,20):
    if(i%3==0):
        print("Tree")
    elif(i%5==0):
        print("Five")
    else:
        print(i)

print("out of for loop ")
'''
'''
# nested for loop
for i in range(3):
    num=1
    for j in range(3):
        print(num,end=" ")
        num=num+1

    print()
'''
# asserts

name = input("Enter your  name :- ")
age=int(input("Enter  your age : -"))
assert age>0,"... age - ve nasave"
if(age>18):
    print(name,"Eligible for voting ")
else:
    print(name," you are not eligible for voting")




























