'''
#type1
str1='core2web'
print(str1)
print(type(str1))
print(len(str1))
'''
'''
#type2
str2="Incubator"
print(str2)
print(type(str2))
print(len(str2))
'''
#type3
#str3='''Biencaps
#System
#pvt
#ltd'''

'''
print(str3)
print(type(str3))
print(len(str3))
'''
'''
str1='Welcome to "iit" Narhe'
print(str1)

str2="Welcome to \t core2web \npune"
print(str2)

str3="\u0906 \u0908"
str4="\u0915 \u0916 \u0917"

print(str3)
print(str4)

'''

#>>>>>>>>>>>>>>>>>>> Access
'''
str1="Core2Web"
print(str1)
print(str1[3])
print(str1[7])
print(str1[-2])
print(str1[-5])

print(str1[::2])
print(str1[2:5:])
print(str1[-2:-5:-1])
print(str1[-3::-1])
print(str1[::-1])
print(str1[::])
print("=====")
print(str1[-2:-5:1])
'''
'''
str1="core2web"
str2="core2web"
print(str1 == str2)
print(str1 is str2)
print(id(str1)==id(str2))
'''
'''
str3="Incubator"
str4="incubator"
print(str3==str4)
'''

'''
#methods 
#Capitalize()
str1="Core2WEb Incubator"
#print(str1.capitalize())
print(id(str1))
print(id(str1.capitalize()))
'''
'''
#case fold
str1="Core2web Incubator"
str2="core2web Incubator"
print(str1==str2)
print(str1.casefold()==str2.casefold())
'''
'''
#center
str3="Core2Web"
print(str3.center(16,"#"))
'''
'''
#count()
str1="Core2web Incubator"
print(str1.count("b"))
'''
'''
#endswith()
str1="Core2web Incubator"
print(str1.endswith("hash"))
print(str1.endswith("tor"))
print(str1.endswith("web"))
'''
'''
#expandtabs()
str11="core2web\tincubator"
print(str11)
print(str11.expandtabs(2))
'''
#find
'''
str6=input("Enter main string: ")
sub=input("Enter the sub string: ")
if sub in str6:
    print(sub+" Found")
else:
    print(sub+" Not found")


'''


#rfind()
'''
str7=input("Enter main string: ")
sub1=input("Enter the sub string: ")
n=str7.rfind(sub1)
if n==-1:
    print("{} not found".format(sub1))
else:
    print("{} found at index {}".format(sub1,n))

'''

''''
#code21     #isalnum:- alphanumeric :-  if every chacter is 
str1="core2web"
print(str1.isalnum())
str2="coreweb"
print(str2.isalnum())
str3="123"
print(str3.isalnum())
'''

'''
#code 22
#isascii()
str1="core2web"
print(str1.isascii())
'''
'''
#code 23  # isalpha :- only alphabets should be there then give true
str1="core2web"
print(str1.isalpha())
str2="Biencaps"
print(str2.isalpha())

'''
'''
#code24 #isdigit()
str1="123"
#print(str1.isdigit())
#print(str1.isdecimal())
str3="0123"

print(str3.isdigit())
print(str3.isdecimal())

str4="shashi"
print(str4.isdigit())
print(str4.isdecimal())

str5=""

print(str5.isdigit())
print(str5.isdecimal())

'''
'''
#code 25 #join()
str1="core2web"
print("_".join(str1))
str2=["core2web","incubator","biencaps"]
print("_".join(str2))
str3=["core2web","incubator","biemcaps"]
print("*".join(str1))
'''
'''

#code26 #ljust()
str1="core2web"
print(str1.ljust(12))
print(str1.ljust(12,"#"))
'''
'''
#code27 #rjust()
str1="core2web"
print(str1.rjust(12))
print(str1.rjust(12,"#"))
'''

'''
#code28 #strip() lstrip()  rstrip()
str1="  core2web  "
print(str1)
print(str1.strip())
print(str1.lstrip())
print(str1.rstrip())
'''


#code29 #partition(),rpartition()
'''
str1="core2webincubator"
print(str1)
print(str1.partition("web"))
print(str1.partition("hash"))
print(str1.rpartition("web"))
'''
'''
#code30 #
str1="core2web,incubator,biencaps"
print(str1.split())
print(str1.split("    "))
print(str1.split(","))
'''

'''
#code31   Multiple values in single input
#code31   Multiple values in single input
x=int(input("Enter the first int : "))
y=int(input("Enter the second int: "))
z=int(input("Enter the third int: "))
print(x+y+z)
'''

'''
x1,y1,z1=[int (val) for val in input("Enter first int : ").split() ]
print(x1+y1+z1)
'''
'''
x2,y2,z2=[int (val) for val in input("Enter first int : ").split(",") ]
print(x2+y2+z2)
'''

'''
#code32 #encode()
str1="Core2Web Biencaps"
print(str1)
print(str1.encode('utf-8'))
encode=str1.encode('utf-8')
print(encode)
decode=encode.decode('utf-8')
print(decode)
'''
'''
#code33 #format()
str1=input("Enter string: ")
strlen=len(str1)
print(" length of {}  is :-  {} ".format(str1,strlen))
'''
'''
#code34 #format_map()
user={'name':'Shashi','age':32,'city':'Pune'}
info="Hello,{name}! You are age{age}years old and live in {city}.".format_map(user)
print(info)
'''
'''
player={'name':'virat kohli','jerNo':18}
print('player name{name} and jerNo is {jerNo}'.format_map(player))
'''
'''
#code35 #index()
str1='Core2Web Biencaps incubator'
print(str1.index('Biencaps'))
'''

'''
#code36 #isidentifier()  string can be valid for python vanriable class function named 
str1='core2web_Biencaps'
print(str1.isidentifier())
'''
'''
str2='class'
print(str2.isidentifier())
'''
'''
str3='core2web'
print(str3.isidentifier())
'''

'''
#code 37  #solwer()  check all alphabet  are in lower case or not
str1="core2web"
str2="incuBator"
str3="biencaps"
print(str1.islower())
print(str2.islower())
print(str3.islower())
'''
'''
#code38 #isnumeric
numeric_str1="12345"
numeric_str2="12.34"
numeric_str3="-123"
non_numeric_str="abc123"
print(numeric_str1.isnumeric())
print(numeric_str2.isnumeric())
print(numeric_str3.isnumeric())
print(non_numeric_str.isnumeric())

'''

#code39     #isprintable()  check all characters in string are printable on screen or not 
'''
str1="Hello ,World!"
str2="Line 1\nLine 2"
str3="\t"
print(str1.isprintable())
print(str2.isprintable())
print(str3.isprintable())
'''
'''
#code40 #isspace()
str1=" "
str2="\t\t"
str3="Core2Web Biencaps"
str4=""
print(str1.isspace())
print(str2.isspace())
print(str3.isspace())
print(str4.isspace())
'''
'''
#code41 #istitle()    check every first letter in word is uppercase or not 
str1="Core2Web Biencaps"
str2="incubator biencaps"
str3="Core2web biencaps INCUBATOR"
str4="Biencaps"
print(str1.istitle())
print(str2.istitle())
print(str3.istitle())
print(str4.istitle())
'''

'''
#code42 #issuper()
str1="CORE2WEB"
str2="Core2web"
str3="Core2Web"
str4="corweb"
print(str1.isupper())
print(str2.isupper())
print(str3.isupper())
print(str4.isupper())
'''
'''
#code44 #lower  make all characters in lower case
str1="CORE2WEB"
str2=input("Enter string :- ")
print(str1.lower())
print(str2.lower())
'''
'''
#ode44 #replace()
str1="Core2web,incubator!"
str2=str1.replace("Core2web","Biencaps")
print(str1.replace("incubator","Core2web"))
print(str1)
print(str2)
'''
'''
#code45 #rindex()
str1="Core2web biencaps Core2web incubator Core2web"
#print(len(str1))
print("Index of the last 'Core2web'.",str1.rindex('Core2web'))
str2="Core2web Biencaps Core2web incubator Core2web"
#print(str2.rindex("Shashi"))
'''
'''
#code47   #rsplit()
str1="Biencaps Core2web incubator"
str2=str1.rsplit()
print(str1)
print(str2)
'''
'''
#code48 #splitline()    r:- carriege return , move cursor to the  beginning of the same line
str1="Core2web\nincubator\rBiencaps\nShashi Bagal"
str2=str1.splitlines()
print(str1)
print(str2)
'''
'''
str3="Core2web incubator Biencaps"
print(str3.splitlines())
'''
'''
#code49 #startwith
str1="Core2web"
print(str1.startswith("Core"))
print(str1.startswith("web"))
'''
'''
#code 50  #swapcase()  make upper case letter to lower case and vice versa
str1="Shashi bagal"
print(id(str1))
print(str1.swapcase())
str2="coreWEB"
print(str2.swapcase())
'''
'''
#code 51 #title  make first letter of every word is uppercase
str1="core2web incubator"
str2="CORE2WEB biencaps"
print(str1.title())
print(str2.title())
'''
'''
#code 52 #upper()
str1="Core2web"
str2="biencaps"
str3="INCUBATOR"
print(str1.upper())
print(str2.upper())
print(str3.upper())
'''
'''
#code 53 #zfill()
str1="core"
print(str1.zfill(7))
str2="core2web"
print(str2.zfill(12))
'''




















