#  arithmaical operators

# a = 2
# b = 3
# c = a+b
# print(c)

# a = 4
# b = 6
# c=a+b
# d=a-b
# e=a*b
# f=a/b
# print(c)
# print(d)
# print(e)
# print(f)

# assignment operator
# a = 5
# a-=5
# print(a)

# # comparison operator
# x=4>5
# print(x)
# d=5==5
# # print(d)
# y= 5!=5
# print(y)

# logical operator
# and, or, not 
# x= True
# y= False
# z= x and y
# print(z)
# print(x or y)
# print(not x)
# print(not y)v
# print(not z)
# #print(not (True and False)) #can't use "and" as a function but can use "not" as a function
# print(not (x and y)) #can use "not" as a function


#type casting
# a = 5
# print(type(a))
# b = "5"
# print(type(b))
# c=str(a)
# print(type(c))


# input() function
# a=input("enter your name:")
# print("your name is",a)
# # b = input("enter a number:")
# # print("your number is",b)
# a=input("enter a number: ")
# b=input("enter a number: ")

# print("number a is: ",a)
# print("number b is: ",b)
# print("sum = ", a+b) #this will print the sum of two numbers as a string3

# a=int(input("enter a number: "))
# b=int(input("enter a number: "))
# print("number a is: ",a)
# print("number b is: ",b)
# print("sum = ", a+b)
# a = int(input("enter a number: "))
# b = int(input("enter a number: "))
# print("a is greater than b is:", a>b)

# a = int(input("enter a number: "))
# b = int(input("enter a number: "))
# print("average of a and b is: ", (a+b)/2)

# A = int(input("enter a number: "))
# print("square of A is: ", A**2)
# print("square of A is: ", A*A )   #A^2 is not alid

#string slicing
# name = "Navshri"
# nameshort = name[0:3]
# print(nameshort)
# print(name[0:3]) #this will print the first three letters of the string
# nameshort = name[-4:-1] #this will print the last three letters of the string
# print(nameshort)
# nameshort = name[5:8] #this will print the second, third and fourth letters of the string
# print(nameshort)
# name = "Navshri"
# nameshort = name[1:7:2] #this will print the second, fourth and sixth letters of the string
# print(nameshort)
# name = "0123456789"
# nameshort = name[1:9:3]
# print(nameshort)
# print(name[0::3])   #0369  
# print(name[0:])     #0123456789
# print(name[:])      #0123456789
# print(name[0::2])   #02468
# print(name[:9])   #012345678

####length of string
# name = "navshriii"
# print(len(name))    
# print(name.endswith("iii"))  
# print(name.startswith("nav"))  
# print(name.count("i"))
# print(name.capitalize())

##--------------------escape sequence characters--------------
# a = "hello navshri \n how are you"   ##\n is used to print the next line
# print(a)
# a = "hello navshri \t how are you"   ##\t is used to print a tab
# print(a)
# a = "hello \"navshri\" \n how are you"   ##\" is used to print double quotes
# print(a)
# a = "hello \'navshri\' \n how are you"   ##\' is used to print single quotes
# print(a)
# a = "hello \\navshri\\ \n how are you"   ##\\ is used to print backslash
# print(a)
# a = "hello \bnavshri\b \n how are you"   ##\b is used to print backspace
# print(a)

##-------------problems--------------

# name = input("enter your name")
# print(f"good afternoon {name}")

# letter = '''Dear <|name|>
# you are selected! \n <|date|>'''
# name = input("enter your name: ")
# date = input("enter the date: ")
# # print(f"Dear <|{name}|> \n you are selected! \n <|{date}|>")
# letter=(letter.replace("name", name))
# letter=(letter.replace("date", date))
# print(letter)

# letter = '''Dear <|name|>,
# You are selected!
# <|date|>'''
# print(letter.replace("<|name|>", "navshri").replace("<|date|>", "15 dcember 2026"))

# a = "japan is a good technology  country"
# print(a.find("  "))
# print(a.replace("  "," "))

# a = "hello bro, \n where are you from!"
# print(a)


##------------lists method------------
# a = ["apple", 5, 3.245, True, "navshri", "hello"]
# print(a[0])
# a[2] = "grapes"
# print(a[2])

# a = ["apple", 5, 3.245, True, "navshri", "hello"]
# a.append("node")
# print(a)

# apple = [5,96,3,75,2,8,2,54,48,89,5,6,7,48]
# apple.sort()    #this will sort the list in ascending order
# print(apple)
# name = ['d','t','s','a','e','n','g',"w","u"]
# name.sort()
# print(name)

# apple = [5,96,3,75,2,8,2,54,48,89,5,6,7,48]
# #apple.reverse()  #this will reverse the list
# # print(apple)
# # apple.insert(1, 100)  #this will insert 100 at index 1
# # print(apple)
# # # # apple.insert(5) #this will insert 5 at index 5
# # # print(apple)
# # print(apple[2:5])  #this will print the list from index 2 to 5
# # print(apple.pop(5))  #this will remove the element at index 5
# apple.pop(9)
# print(apple) #this will print the list after removing the element at index 9
# value = apple.pop(3) #this will remmove the element at index 3 and store it in the variable value
# print(value)
# print(apple) #this will print the list after removing the element at index 3


##-------------------------tupple method----------------
# a = ("lion",255,'student',48.65,"network","false")
# print(a)
# print(type(a))
# b = ["lion","navshri"]  ##if we are using square bracket so print list 
# print(type(b))
# b = ("lion","navshri")   ##if we are using more than one value so print tuple
# print(type(b))

# a = (1,2,3,4,5,6)
# apple =  a[1:5]
# print(apple) #print between 1 to 5
# a,b,c,d,e,f = a
# print(a,b,c,d,e,f)  ##convert into value of variable a

 #---------operations of tupel-------------
# ----<concatenation>--------
# tuple1=(1,3,5)
# tuple2=(2,3,5)
# concatenation = tuple1+tuple2  ##add 
# print(concatenation)

##------->repeatition<----------
# a = (1,2,3,4)
# repeated = a*2
# print(repeated)

#------membership-------
# membership = (1,2,3,4,)
# print(2 in membership)
# print(6 in membership)
# print(8 not in membership)

#-------length-------
# cat = ("engineer","navshri") 
#print(len(cat))    #it count words in the tupel

#-----------count------
# a = (1,2,3,3,4,5)
# print(a.count(3))  ##here is counting 

#-------------######------------
###write a program to store 4 fruits in a list entered  by the user
# fruits = []
# f1 =  input("fruit name")
# fruits.append(f1)
# f2 =  input("fruit name")
# fruits.append(f2)
# f3 =  input("fruit name")
# fruits.append(f3)
# f4 =  input("fruit name")
# fruits.append(f4)
# print(fruits)
# print(type(fruits))

###write a program to store marks in list enter by the user also sort it
# marks = []
# a = int(input("marks"))
# marks.append(a)
# b= int(input("marks"))
# marks.append(b)
# c = int(input("marks"))
# marks.append(c)
# print(marks)
# marks.sort()
# print(marks)

############------------Dictionary------------
#------------properties 
#1. it is unordered
#2. its mutable (change kar sakte hai)
#3. its indexed
#4. can not contain duplicate keys

#3--------DICTIONARY METHOD--------
# marks = {
#     "lion" : 100,       ##----****interview******--------
#     "horse" : 78,
#     "monkey" : 47,
#     0:"lion"
#     # 35: "lion", 
#     # 79:"a",
#     #   57:"b" ,
#     #   87:"v"

# }
# #print(marks, type(marks))
# # print(marks["lion"])
# print(marks.keys())
# print(marks.values())
# marks.update({"lion": 95, "snake":100})
# print(marks)
# mark = sorted(marks)
# print("sorted marks: ", mark)

# print(marks.get(1)) #prints none
# print(marks["lion2"]) #returns an error

##---------pop method-------------
# a = (marks.pop("lion"))  #remove lion
# print(marks)

# ##-------popitema = (marks.pop("lion"))  #remove lion
# a = (marks.popitem())   #jo last me add kiya tha usse remove karega(0:lion)
# print(marks)

###########-------SET METHOD------############
# e = set() #don't use s = {} as it will create an empty dictionary
# s = {1, 5, 32, 5, 5,} ##repeatation is not allowd
# print(s)
# s = {3, 'a', 78, "ball",23}
# print(s, type(s))

# ##------ADDD METHOD---------
# s.add(456)
# print(s, type(s))

####--------REMOVE------
# s = {2,4,3,6,5}
# s.remove(4)
# print(s)

####---------CLEAR-------
# s.clear()
# print(s)

###------UNION--------
# s1 = {3, 5, 7, 2}
# s2 = {6, 9.3, 7}
# print(s1.union(s2))  ###s1 and s2 addd

# #####--------intersection---------
# print(s1.intersection(s2))  ###print common no. from s1 and s2

# #####-------SUBSET--------
# print({3,5}.issubset(s1)) ####----true

###----##############----#######
#(write a programe to create a dictionary of hindi words with values as their english translation.
#provide user with an option to look it up)
# word = {
#     "uttar" : "answer",
#     "paani" : "water",
#     "ghadi" : "watch"
# }
# hindi = input("enter your word: ")
# print(word[hindi])

#(write a program to input eight numbers from the user and display all the unique numbers(once))
# s = set()
# n = input("enter number 1: ")
# s.add(int(n))
# n = input("enter number 2: ")
# s.add(int(n))
# n = input("enter number 3: ")
# s.add(int(n))
# n = input("enter number 4: ")
# s.add(int(n))
# n = input("enter number 5: ")
# s.add(int(n))
# n = input("enter number 6: ")
# s.add(int(n))
# n = input("enter number 7: ")
# s.add(int(n))
# n = input("enter number 8: ")
# s.add(int(n))
# print(s)

#can we have a set with 18(int) and '18'(str) as a value in it?
# s = set()
# s.add(18)
# s.add('18')
# print(s)

# what will be the length of following set s
# s = set()
# s.add(20)
# s.add(20.0)
# s.add('20') #length of s after there operations?
# print(len(s))
#ans = 1

# s = {}
# what is the type of 's'? 
# s = {}
# s = ('s')
# print(type(s)) #ans = 'str'

#question:- what does this print, and why?
# x = 5
# x -= 3
# print(x != 3) #false(0)

# #:- what is the output of
# print(True or False and False) #which operator run first and why?
# ##false

#  ##:- for name = "0123456789", predict each result:
# name = "0123456789"
# name[2:8:3]  ##2,8,3
# name[::-1]  ##
# name[-4:-1] ##6,9

# print(name[0:1:9]) # 

# name = int(input("enter your name:"))
# print(f"good afternoon (name)")

# a = int(input("enter number:",))
# print("your number is:", a)

# # listt.appfront("hello") ##--no

# t = (10, 20, 30)
# t = (100, 20, 30)
# t[0] = 100  ##tuple is immutable so we can not assign the value )

# {"a": 1, "a": 2}###

# mark = int(input("input"enter your marks"))
