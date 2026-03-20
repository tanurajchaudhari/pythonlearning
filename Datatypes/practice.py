student={
        "id":1001,
        "Name":"Tanuraj",
        "age":21,
        "Marks":88.87,
        }
print(student);
print(student.get("grade"));
student["grade"]='A';
student["marks"]=90;
print(student);
print(student.get("grade"));
student.pop("age")      # remove by key
print(student)

student.popitem()       # remove last inserted pair
print(student)

del student["id"]       # delete by key
print(student)

student.clear()         # remove all
print(student)          # {}
student={
        "id":1001,
        "Name":"Tanuraj",
        "age":21,
        "Marks":88.87,
        
        }
student["grade"]='A';
student["Marks"]=90;
print(student);

#lopping over dictionary
for k in student:
    print(k);

for v in student.values():
    print(v);

for k,v in student.items():
    print("Key :- ",k," Value is :- ",v);

print (type(student.items()));

