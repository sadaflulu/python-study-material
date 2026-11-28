# lab 2
# print("hello world")

# lab 3
# import keyword
# key=keyword.kwlist
# print(key)

# lab3
#printing multiple values separated by a space
#print("the answer is",42,"and pi is approximately",3.14)

#lab4
#1.JOINING OUR NAME
# firstname="sadaf"
# secondname="lulu"
# print("hello," +firstname+ " " +secondname )
#2.F STRING
# Why do we use f-string?
# No need to use multiple + operators.
# We can insert variables directly into text.
# It makes the program easier to read.
# We can insert numbers and calculations too
# age=30
# print(f"iam {age} years old.")
#3.END FUNCTION
# print("edunet",end=" ")
# print("foundation")
#4.multiline print
# print("sadaf\n\tlulu ")

#lab5
# print(f"The result of {15}+{4} is: {15 + 4}")
# print(f"The result of {15}-{4} is: {15 - 4}")
# print(f"The result of {15}*{4} is: {15 * 4}")
# print(f"The result of {15}/{4} is: {15 / 4}")
# print(f"The result of {15}**{4} is: {15 ** 4}")
# print(f"The result of {15}//{4} is: {15 // 4}")
# print(f"The result of {15}%{4} is: {15 % 4}")

#lab6
#1.inserting space b/w outputs using commas
# print("the sum of 5 and 3 is",5+3)
# print("the product of 4 and 7 is",4*7)
#2.insert space using sep
# print("5","+","3","=",5+3,sep=" ")
#3.insert text at the end of statement using end parameter
# print("5 + 3 =",end=" ")
# print(5+3)
# print("4 * 7=",end=" ")
# print(4*7)

#lab7
#Single line comment
# x=10
# print(x)

#multi-line printing with multiple print with single print statement
# print("""this is line one.
# this is line two
# this is line three.""")

#lab8

#multi line block comments using triple-quoted string literals
# '''
# this is a bloock comment using triple-quoted strung literals.
# it can span multiple lines and is often used to expalain
# larger ssections of code.
# '''

# x=10
# result=x*2
# print(result)

#lab10
#valid variable names
# variable_name=10
# _variable_name=20
# name1="edunet"
# _name2="foundation"

#invalid variable name
#1variable=15
#$variable=30

#python is acase sentsitive variable
# variable="lowercase"
# Variable="uppercase"
# VARIABLE="All CAPS"

# print(variable)
# print(Variable)
# print(VARIABLE)

#multiple value assignment
# a=b=c=10 #All variable a,b,and c now hold the value 10

#multiple value assignment
#x,y,z=1,2,3 #x gets 1,y gets 2, z gets 3

#assigning integer lilterals to variables
# cmplx11=10+3j
# cmplx2=-5-4j
# cmplx3=0+0j
#performing operations
# sum=cmplx11+cmplx2
# product=cmplx11*2
# difference=cmplx11-cmplx2
# print("\nfloating-point values:")
# print(sum)

#lab12
#string-quoted strings with single -quoted operation
# single_quoted="hello,world"
# length=len(single_quoted)
# upper=single_quoted.upper()
# lower=single_quoted.lower()
# contains_substring="world" in single_quoted
# print("length of helloworld:",length)
# print(upper)
# print(lower)
# print(contains_substring)

#lab13
#integer value
# int=10
#integer to flloat
# float1=float(int)
# print(float1)
# print(type(float1))#to see data type

#lab15
# a=15
# b=4
# #addition
# additon_result=a+b
# print("addition:{}+{}={}".format(a,b,additon_result))#this is method using like a f string

#lab16
# x=10
# #addition assignment
# x+=3
# print(x)

#lab17
# #define two variables
# a=10
# b=20
# #assign
# print(f"{a}=={b}:{a==b}")
# #not equal to
# print(f"{a}!={b}:{a==b}")
# #greater than
# print(f"{a}>{b}:{a>b}")
# #less than
# print(f"{a}<{b}:{a<b}")
# #greater than or equal to
# print(f"{a}>{b}:{a>b}")
# #less than 
# print(f"{a}>={b}:{a>=b}")
# #greater than or equal to
# print(f"{a}<={b}:{a<=b}")

#lab18
#logical operator
# a=10
# b=5
# c=20
# print("logical AND:(a<b)and(b<c):",(a<b)and(b<c))
# print("logical or:(a<b)or(b<c):",(a<b)or(b<c))
# print("logical not:(a<b)not(b<c):",not(a>b))
# print("combined logical operator:(a<b)and(b<c) or not(a>c):",
#       (a<b) and (b<c) or not (a>c))

#lab19
#bitwise operator
# a=60 
# b=13
#bitwise and,or,xor
# print("bitwise AND:60&13=",a&b,"(binary:",bin(a&b)+")")
# print("bitwise or:60&13=",a|b,"(binary:",bin(a|b)+")")
# print("bitwise xor:60&13=",a^b,"(binary:",bin(a^b)+")")

# print("bitwise not: ~6o=",~a,"binary:",bin(~a)+")")
# print("bitwise left shift: 60<<2=",a<<2,"(binary:",bin(a<<2)+")")
# print("bitwise right shift: 60>>2=",a>>2,"(binary:",bin(a>>2)+")")

#lab 20
#identity operators
# x=[1,2,3]
# y=[1,2,3]
# z=x
# print(f"x is y:{x is y}") #false,x and y are different objects
# print(f"x is y:{x is z}") #true,x and y are different objects
# print(f"x is not y:{x is not y }")#true,x and y are different objects
# print(f"x is not z:{x is not z}")#false,x and y are different objects

#membership operators
# define a sequemce and a value
# sequence=[1,2,3,4,5]
# value=3
# value_not_in=10

# print(f"{value} in sequence:{value in sequence}")#true ,value is in the list
# print(f"{value_not_in} in sequence:{value not in sequence}")#false,value_not_in is not in the list
# print(f"{value} not in sequence: {value not in sequence}")#false,value is in the list
# print(f"{value_not_in} not in sequence:{value in sequence}")#true,value_not in is not in the list

#lab 21
#input
# name=input("enter your name:-")
# #handle multiple inputs
# x,y=map(int,input("enter two numbers separated by space:").split())
# print(f"sum of {x} and {y} is : {x+y}")
# #decison making
# marks=int(input("enter the marks"))
# if marks>=50:
#     print("congratulations!")
# else:
#     print("sorry,yo failed")

#lab 22
# temp=int(input("enter temperature"))
# if temp<0:
#     print("its freezing")
# #IF and ELSE
# num=input("enter the number")
# if num % 2==0:
#     print("the number is even.")
# else:
#     print("the number is odd.")

# #ifelis
# marks=int(input("enter the marks"))
# if marks>=90:
#     print("grade:A")
# elif marks>=80:
#     print("grade=B")
# elif marks>=70:
#     print("grade=C")
# else:
#     print("grade:F")

#nestedif
# num=int(input("enter the number"))
# if num >= 0:
#     if num == 0:
#         print("the num is zero")
#     else:
#         print(f"{num} is positive")
# else:
#     print(f"{num} is negative")

#lab 23
# a=int(input("enter the number:"))
# b=int(input("enter the number:"))
# sum=a+b
# print("the sum of",a,"and",b,"is:",sum)

#lab 24
# bool1=True
# bool2=True

# if bool1 and bool2:
#     print("both condition are true.")
# else:
#     print("at least one condition is false.")

#lab 25
# temp=input("enter the temp(eg,45C,100F)")
# degree=int(temp[:-1]) #extract the numerical part
# i_conversion=temp[-1]#extract the convention part
# if i_conversion.upper()=="C":
#     result=int(round(9*degree)/5+32)
#     o_conversion="fahrenheit"
# elif i_conversion.upper()=="F":
#     result=int(round(degree - 32)*5/9)
#     o_conversion="Celsius"
# else:
#     print("input proper convention")
#     quit()
# print("the temperature in",o_conversion,"is",result,"degrees")
#lab 26
# month_name=input("enter the month name:").lower()
# if month_name=="january" or month_name=="march" or month_name=="may" or month_name=="july" or month_name=="august" or month_name=="october" or month_name=="december":
#     days=31
# elif month_name=="april" or month_name=="june" or month_name=="september" or month_name=="november":
#     days=30
# elif month_name=="february":
#     days=28
# else:
#     days="invalid month name"
# print(f"the number of days in{month_name.capitalize()} is:{days}")
#lab 27
#for 
# word="edunet foundation"
# for letter in word:
#     print(letter)
#using range to iterate from 0 to 4
# for i in range(0,5):
#     print(i)
#nestef for loop
# rows=5
# for i in range(1,rows+1):
#     #inner loop fpr printing asterisks in each row
#     for j in range(i):
#         print("*",end=" ")
#     print()
#brk
# for i in range(10):
#     if i == 5:
#         break
#     print(i)
# #continue
# for i in range(10):
#     if i % 2==0:
#         continue
#     print(i)
#using else with for loop
# for i in range (5):
#     print(i)
# else:
#     print("loop completed succesfully")
#lab 28
# counter=1
# while counter <=5:
#     print(counter)
#     counter+=1


#correct number guess
# correct_number=7
# guess=0
# while guess != correct_number:
#     print("it is wrong ,try again")
#     guess=int(input("guess the number the correct number:-"))
# print("congratulations! you guessed the correct number")
    
#decrement the number until it reaches 5, then break the loop
# number=10
# while number>=0:
#     print(number)
#     number -=1
#     if number ==5:
#         break
# print("loop terminated")
#infinite while loop
# while True:
#     name=input("enter your name(type 'exit' to stop):")
#     if name.lower()=="exit":
#         break
#     print(f"hello,{name}")
# print("loop existed")

#lab 29
# start_number=int(input("enter the starting number:"))
# end_number=int(input("enter the ending number:"))
# if start_number>end_number:
#     print("the staring number must be less than ending number")
# else:
#     print(f"numbers between{start_number}and {end_number}that are divisible by 3 and multiples of 5:")
#     for num in range(start_number,end_number+1):
#         if num%3==0 and num%5==0:
#             print(num)

# #lab 30#doubt
# start_num=int(input("enter the starting number:"))
# end_number=int(input("enter the ending number:"))
# a,b=0,1
# fibonacci_series=[]
# while a<= end_number:
#     if a >= start_num:
#         fibonacci_series.append(a)
#     a,b=b,a+b
# if fibonacci_series.append(a):
#     print(f"fionacci series between {start_num} and {end_number}is:")
#     print(fibonacci_series)
# else:
#     print(f"no fibonacci numbers found between {start_num}and{end_number}")


#lab 31
#implementation to generate and displays the multipliacation table
# num=int(input("enter the number:"))
# for i in range(1,11):
#     result=num*i
#     print(f"{num}x{i}={result}")

#lab32
#task1
#creatinig a list
# fruits=["apple","banana","cherry","mango"]
# print("original list:-",fruits)

#task 2
#implementation of accessing elementsin  list
# first_fruit=fruits[0]
# print(first_fruit)

#task 3
#implementation of slicing a list
# slicing=fruits[:3]
# print(slicing)

#task4
#adding a element to the list
# fruits.append("grape")
# print(fruits)

#taask 5
#inserting element into a list
# fruits.insert(1,"pineapple")
# print("AT POSITON 1",fruits)

#task 6
#removing element 
# fruits.remove("banana")
# print(fruits)

#task 7
#popping element
# popped_fruits=fruits.pop()
# print(popped_fruits)
# print(fruits)

#taask 8
#length of a list
# length=len(fruits)
# print(length)

#task 9
#checking membership in a list
# is_in_list="apple" in fruits
# print(is_in_list)

#task10
#iterative over a list
# print("iterative over the list:")
# for fruit in fruits:
#     print(fruit)

#task 11
#sorting a list
# fruits.sort()
# print(fruit)

#task 12
# fruits.reverse()
# print(fruits)

#task 13
#list comprehension
# long_fruits=[fruit for fruit in fruits if len(fruits)>5]#syntax=[i for i in range]
# print(long_fruits)

#task 14
#copying a list
# fruits_copy=fruits.copy()
# print("copied list:",fruits_copy)

#task 15
# #clearing a list
# fruits.clear()
# print("list after clearing all elements",fruits)

#task16
#extend alist
# vegetables=["carrot","broccoli","spinach"]
# fruits_copy.extend(vegetables)
# print("extended means added all vegetables:",fruits_copy)

#task17
#counting element
# num_apple=fruits_copy.count("apple")
# print(num_apple)

#task18
#finding index of an element
# carrot_index=fruits_copy.index("carrot")
# print("index of carrot:",carrot_index)

#finding index of an element with if(with if ,if the element didnt there ,error will not show)
# if "carrot" in fruits_copy:
#     carrot_index=fruits_copy.index("carrot")
#     print("index of carrot:",carrot_index)

#task 19
#removing Nan element
# if len(fruits_copy)>2:
#     del fruits_copy[2]
# print(fruits_copy)

#task20
#nestedlist
# nested_list= [fruits_copy,vegetables]
# print("nested list:",nested_list)
# print(nested_list[0])#two see from nested lisr we have 2 list so we can see list 1 by index 0
# print(nested_list[0][1])#two see an element in a list by indexing first give indexing for nested list then give indexing for an element


#lab 33
#task 1
#implementation of tuple   
# my_tuple=(10,20,30,40)
# print("tuple",my_tuple)

#task2
#accessing tuple element
# print("first element:",my_tuple[0])
# print("last element:",my_tuple[-1])

#task3
#implementation of slicing a tuple
# print("slice [1:4]",my_tuple[1:4])
# print("to index 3",my_tuple[:3])
# print("from index2",my_tuple[2:])

#task4
#concatenating two tuple
# extra_tuple=(70,80,90)
# concatinated=my_tuple+extra_tuple
# print(concatinated)

#task5
#iterating through a tuple
# for item in my_tuple:
#     print("item:",item)

#task6
#membership test
# print(30 in my_tuple)

#task7
#implementation of nested tuple and accesing their element
# nested_tuple=(my_tuple,(70,80,90))
# print(nested_tuple)
# print(nested_tuple[0][1])#from first list ,secomnd element
# print(nested_tuple[1][1])#from second list ,second element

#task8
#applying built functions on tuple
# print(len(my_tuple))
# print(max(my_tuple))
# print(min(my_tuple))
# print(sum(my_tuple))

#task9
#implementation of a updating tuple
# temp_list=list(my_tuple)
# temp_list[2]=99
# updated_tuple=tuple(temp_list)
# print(updated_tuple)

#task10
#deleting a tuple
# del my_tuple

#lab34
#task1
#creating and accesssing string
# my_string="hello,edunet"
# print(my_string)
# print(my_string[0])
# print("last character:",my_string[-1])

#task2
#concatenating and repition
# str1="edunet"
# str2="foundation"
# concat_string=str1+" "+str2
# repeated=concat_string*3
# print(concat_string)
# print(repeated)

#task3
# upper_string=my_string.upper()
# lower_string=my_string.lower()
# title_string=my_string.title()
# swapcase_str=my_string.swapcase()
# print(upper_string)
# print(lower_string)
# print(title_string)
# print(swapcase_str)

#task4
#searching in string
# substring="edunet"
# found_index=my_string.find(substring)
# if found_index != -1:
#     print(f"substring '{substring}' found at index '{found_index}'")
# else:
#     print(f"substring '{substring}' not found")

#task5
#replacing substring
# new_string=my_string.replace("edunet","world")
# print("string after replacement:",new_string)

#task6
#string formating
# name="sadaf"
# age=25
# formatted_str=f"my name is {name} and iam {age} years old"
# print("formattedstring",formatted_str)

#task7
#original string with extra spaces
# text="  extra sspaces  " 

# padded="***hello ,edunet***"
# print(padded)

# trimmed=text.strip()
# print(trimmed)

#task8
#splitting and joining string
# sentence="python is fun"
# words=sentence.split()
# joined_sentence="-" .join(words)
# print("splitted words:",words)
# print("joined sentencde:",joined_sentence)

#task9
#counting character
# char_count=my_string.count("o")
# print(f"character 'o' appers {char_count} times in the string")

#task10
# is_alpha="hello".isalpha
# is_digit="12345".isdigit
# is_alnum="hello123".isalnum()
# is_space="   ".isspace()
# print("is'  'all spaces?",is_space)
# print(is_digit)
# print(is_alnum)
# print(is_alnum)

#lab 35
#task1
#creating set
# set_a={1,2,3,4}
# set_b={4,5,6,7}
# print(set_a)
# print(set_b)

#task2
#adding and removing element
# set_a.add(6)
# set_a.remove(1)
# print("set a after adding 6 and removing 1:",set_a)
# print(set_b)

#task3
# union_set=set_a.union(set_b)
# print(union_set)


#task4
#intersection
# intersection=set_a.intersection(set_b)

#task5
# difference=set_a.difference(set_b)
# print(difference)

#task6
#symmetry
# sym_diff=set_a.symmetric_difference(set_b)
# print(sym_diff)

#task7
#subset and superset testing
# set_c={4,5}
# is_subset=set_c.issubset(set_a)
# is_superset=set_a.issuperset(set_c)
# print(is_subset)
# print(is_superset)

#task8
#set membership
# is_membership= 3 in set_a
# print(is_membership)

#task9
#removing duplicates using set
# number_list=[1,2,3,4,4,5,6,6,7]
# unique_number=set(number_list)
# print(unique_number)

#task10
#squres comprehension
# square_set={x**2 for x in range(1,11)}
# print(sorted(square_set))

#task11
#clearing a set
# set_a.clear()
# print(set_a)

#lab 36
#task1
#creating a dictionary
# student_garde={
#     "maria":85,
#     "soumiya":78,
#     "ramar":62
# }

# print("student grades",student_garde)

#task 2
#implementation of accessing a dictionary values
# alice_grade=student_garde["maria"]
# print("marias grade",alice_grade)

#task3
#adding a new  key -value  pair
# student_garde["rashmi"]=88
# print(student_garde)

#task4
#removing a key-value pair
# student_garde.pop("soumiya")
# print("by removing soumya:",student_garde)

#task5
# is_reshmi="rashmi" in student_garde
# print(is_reshmi)

#task6
#implementing of iterative over a dictionary
# print("iterative over a student names and grades: ")
# for student,grade in student_garde.items():
#     print(f"{student}:{grade}")

#task7
#implementation of using the get() methodx
# ramar_grade=student_garde.get("ramar","not found")
# print("ramar's grade:",ramar_grade)

#TASK8
#IMPLEMENTATION OF MERGING DICTIONARIES
# additioal_grades={"bhawani":60,"usha":75}
# student_garde.update(additioal_grades)
# print(student_garde)

#task9
#dictionary comprehension
# squared_numbers={x: x ** 2 for x in range(1,6)}
# print(squared_numbers)

#task10
#hendling nested dictionary
# nested_dict={
#     "usa":{"newyork":80000,"los angeles":400000},
#     "india":{"mumbai":200000,"delhi":15000}
# }
# print(nested_dict)
# my_population=nested_dict["usa"]["newyork"]
# print(my_population)

#task11
#clearing and copying category
# student_grades_copy=student_garde.copy()
# print(student_grades_copy)

# student_garde.clear()
# print(student_garde)


#lab 37
#task1
#functions to add two add numbers
# def add(a,b):
#     result=a+b
#     return result

# def substract (a,b):
#     result=a-b
#     return result

# def multiply (a,b):
#     result=a*b
#     return result

# def divide(a,b):
#     if b!=0:
#         result=a/b
#     else:
#         result="cannot deivide by zero"
#     return result

# a=10
# b=5

# print(add(a,b))
# print(substract(a,b))
# print(multiply(a,b))
# print(divide(a,b))

#lab 38
#task 1
#positional argument
# def greet(name,age):
#     print(f"hello {name},you are {age} years old")
# greet("ramar",30)

#task2
#keyword argument
# def greet (name,age):
#     print(f"hello {name},you are {age} years old")
# greet(age=30,name="maria")

#task 3
#default argument
# def greet(name,age=25):
#     print(f"hello {name},you are {age} years old")

# greet("ramar")
# greet("maria",30)

#task4
#implementation of variable -length argument
# def print_numbers(*args):
#     for number in args:
#         print(number)
# print_numbers(1,2,3,4,5)

#task 5
#Keyword variable -length arguments
# def print_info(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key}:{value}")
# print_info(name="kumar",profession="engineer")
# print_info(country="india",population=1.4e9,capital="new delhi")

# #task 6
# def mixed_arguments(a,b=2,*numbers,**keyword):
#     print(f"a:{a}")
#     print(f"b:{b}")
#     print("num:",numbers)
#     print("keyword",keyword)
# mixed_arguments(1,2,3,4,x=10,y=20)

#lab39
#task 1
#local scope,#ee print porth poyi idaan patula
# def local_scope_example():
#     x=10
#     print(x)
# local_scope_example()
#task 2
# def outer_function():
#     x=10
#     def inner_function():
#         print("enclosing variable x from inner function:",x)

#     inner_function()
# outer_function()

#task3
#global scope
# x=10
# def global_scope_example():
#     print("global variable x:",x)
# global_scope_example()
# print("global variable x outside function",x)

#task4
# x=10
# def modify_scope_example():
#     global x
#     x=20
# modify_scope_example()
# print("global variable x after modification",x)

#lab 40
#factorial calculation
# def factorial(n):
#     #base case
#     if n==0:
#         return 1
#     #recrusive case
#     else:
#         return n*factorial(n-1)
#     #test the factorial function

# n=int(input("enter the num:"))
# print("factorial of 5:",factorial(5))

#fibonacci function
# def fibonnaci(n):
#     if  n<=0:
#         return 0
#     elif n==1:
#         return 1
#     else:
#         return fibonnaci(n-1)+fibonnaci(n-2)
# n=int(input("enter the num:"))
# print("fibonacci number at positon n",n,":",fibonnaci(n))

# import lab_41
# a=10
# b=5
# print(lab_41.add(a,b))
# print(lab_41.substract(a,b))
# print(lab_41.multiply(a,b))
# print(lab_41.divide(a,b))


#lab 42
#imolementation of math module
#task1
# import math
# print("square of 25:",math.sqrt(25))
# print("factorial of 25:",math.factorial(5))
# print("value of 25:",math.pi)
# print("cosine of 45 degree celsius:",math.cos(math.radians(45)))
# #task2
# import datetime
# now=datetime.datetime.now()
# print("current date and time:",now)
# d=datetime.date(2024,8,27)
# print("specific date:",d)
# delta=now-datetime.datetime(2024,1,1)
# print("days since january 1 2024:",delta.days)
# #to display everything in module date time
# import datetime
# print(dir(datetime))
# formatted_date=now.strftime("%y-%m-%d %H:%M:%S")
# print("formatted date and time:",formatted_date)

# #for full name of month
# aa=now.strftime("%B %d, %Y")
# print(aa)

# #for short name of month
# bb=now.strftime("%b %d, %Y")
# print(bb)

# #for number of month
# cc=now.strftime("%m %d, %Y")
# print(cc)

#task3
# import os
# print("current working directory:",os.getcwd())#for current working directory
# print("files in curent directory:",os.listdir('.'))#to list current directory

# #create new directory
# os.makedirs('new_directory',exist_ok=True)
# print("directory 'new_directory' created")
# #to see if it exists ,it will come true
# print(os.path.exists('new_directory'))
# #to list 
# print(os.listdir())
#to remove directory
# os.rmdir('new_directory')
# print("directory 'new_directory' removed")

#For listing files in new directory
# print(os.listdir('new_directory'))

#task 4
#sys module
# import sys
# print("python version:",sys.version)
# print("platform:",sys.platform)
# print("command line arguments:",sys.argv)

#task 5
#implementation of random os module
# import random
# print("random integer between 1 and 10 :",random.randint(1,10))
# print("random float between 0 to 1:",random.random())
# items=["apple","banana","cherry"]
# print("random choice from list:",random.choice(items))

#lab 43
#task 1
# def add(a,b):
#     result=a+b
#     return result

# def substract (a,b):
#     result=a-b
#     return result

# def multiply (a,b):
#     result=a*b
#     return result

# def divide(a,b):
#     if b!=0:
#         result=a/b
#     else:
#         result="cannot deivide by zero"
#     return result

# #task2
# def main():
#     print("simple calculator")
#     print("select operation")
#     print("1.add")
#     print("2.substract")
#     print("3.multiply")
#     print("4.division")
#     choice=input("enter the choice(1,2,3,4):")
#     a=float(input("enter the first number:"))
#     b=float(input("enter the second number:"))
#     if choice=="1":
#         print(add(a,b))
#     elif choice=="2":
#         print(substract(a,b))
#     elif choice=="3":
#         print(multiply(a,b))
#     elif choice=="4":
#         print(divide(a,b))
#     else:
#         print("invalid operator")
# #task 3
# if __name__=="__main__":
#     main()

#lab 44
#exceptional handling
# import math
# def area_circle(radius):
#     if radius<0:
#         raise ValueError("radius cannot be negative")
#     return math.pi*radius**2
# def area_rectangle(length,width):
#     if length<0 or width<0:
#         raise ValueError("length and width cannot be negative")
#     return length*width
# def area_triangle(base,height):
#     if base < 0 or height<0:
#         raise ValueError("base and height cannot be negative")
#     return(base*height)/2
# def main():
#     try:
#         print("select the shape to calculate the area:")
#         print("1.circle")
#         print("2.rectangle")
#         print("3.triangle")
#         choice=int(input("enter your choice(1/2/3):"))
#         if choice==1:
#             radius=float(input("enter the radius of circle:"))
#             area=area_circle(radius)
#             print(f"the area of circle is:{area:.2f}")
#         elif choice==2:
#             length=float(input("enter the length of rectangle:"))
#             width=float(input("enter the width of rectangle:"))
#             area=area_rectangle(length,width)
#             print(f"the area of rectangle is:{area:.2f}")
#         elif choice==3:
#             base=float(input("enter the base of triangle:"))
#             height=float(input("enter the height of triangle:"))
#             triangle=area_triangle(base,height)
#             print(f"the area of triangle is:{area:.2f}")
#         else:
#             print("invalid choice !please select  a valid option ")
#     except ValueError as e:
#         print(f"error:{e}")
#     except Exception as e:
#         print(f"an unexpected error occured :{e}")
# if __name__=="__main__":
#     main()

#lab 45
#exceptional handling
# def divide_numbers():
#     try:
#         num1=int(input("enter the num1:"))
#         num2=int(input("enter the num2:"))
#         result=num1/num2
#         print(result)
#     except ZeroDivisionError:
#         print("cannot divide by zero")
#     except ValueError:
#         print("enter a valid num")
#     finally:
#         print("division operator cmplted")
# divide_numbers()
#lab 46
#exceptional handling
# import os
# def divide_numbers(x,y):
#     try:
#         return x/y
#     except ZeroDivisionError:
#         return"cannot divide by zero"
# def accesing_list_element(list,index):
#     try:
#         return list[index]
#     except IndexError:
#         return"index is out of range"
# def get_dict_value(dct,key):
#     try:
#         return dct[key]
#     except KeyError:
#         return"key not found"
# def convert_to_Integer(value):
#     try:
#         return int(value)
#     except ValueError:
#         return"cannot convert value to integer"
#     except TypeError:
#         return"invalid type conversion"
# print("division example")
# print(divide_numbers(10,0))

# print("\nlist access example" )
# my_list=[1,2,3]
# print(accesing_list_element(my_list,5))

# print("\ndictionary access example" )
# my_dict={'a':1,'b':2}
# print(get_dict_value(my_dict,'c'))

# print("\nlist access example" )
# my_list=[1,2,3]
# print(accesing_list_element(my_list,5))

# print("\ndictonary access example:")
# my_dict={'a':1,'b':2}
# print(get_dict_value(my_dict,'c'))

# print("\ninteger conversion example" )
# print(convert_to_Integer('123abc'))#value error
# print(convert_to_Integer([123]))#type error

#lab 47
#opening the file in write mode
# #task 1
# name=input("enter the name:")
# age=str(input("enter the age:"))#str because integer writing cannot allowed

# file=open('student.txt','w')
# file.write("name"+ name +"\n")
# file.write("age"+ age +"\n")
# file.close()
#task 2
# file=open('student.txt','r')
# content=file.read()
# print(content)
# file.close()
#task3 read line by line
# file=open('student.txt','r')
# print(" read line by line")
# lines=file.readline()
# for line in lines:
#     print(line,end='')
#task 4
# file=open('student.txt','r')
# print("read all lines at once")
# line=file.readline()
# line1=file.readline()
# line3=file.readline()
# print(line)
# print(line1)
# print(line3)
# file.close()

#task 5append
# file=open('student.txt','a')
# file.write("details of me")
# file.close()
#task 6 with open-close automatically
# with open('student.txt','r')as file:
#     content=file.read()
#     print(content)
#task8

# file_path="student.txt"
# if os.path.exists(file_path):
#     print(f" '{file_path}' exists.")
# else:
#     print(f"'{file_path}' does not exist.")
#task9
#handling file exceptions
# try:
#     with open('non_exist_file.txt','r') as file:
#         content = file.read()
# except FileNotFoundError:
#     print("this file doesnot exist")


# lab 48
#task1
# import os
# implementation of creating new directory'
# directory_path="new directory"
# os.makedirs(directory_path,exist_ok=True)
# print(f"directory'{directory_path}'created")

#task 2
# # renaming
# current_name="new directory"
# new_name="neww_directory"
# os.rename(current_name,new_name)
# print(f"changed{current_name}to{new_name}")

# or 
# if not os.path.exists(new_name):
#     os.rename(current_name, new_name)
#     print("Directory renamed successfully")
# else:
#     print("Directory already exists")

#task 3
#removing the directory
# import shutil
# directory_path='neww_directory'
# # shutil.rmtree(directory_path)
# # print(f"directory'{directory_path}'deleted")

#endho evedeyo thakarar pole remove avinilla

# import shutil
# import os

# directory_path = "neww_directory"

# if os.path.exists(directory_path):
#     shutil.rmtree(directory_path)
#     print(f"Directory '{directory_path}' deleted")
# else:
#     print("Directory does not exist")

#task4
#list all files
# directory_path='.'#'.' is a shortcut for saying "look inside my current folder.
# content=os.listdir(directory_path)
# print(f"content of {directory_path}")
# for item in content:
#     print(item)

#task5
# current_directory=os.getcwd()
# print(f"current working directory:{current_directory}")

# #change to the parent directory
# os.chdir('..')#Means the parent directory (one folder above)
# print(f"changed working directory to:{os.getcwd()}")

#task6
#creating and writing files in directory
# file_path="example.txt"
# with open(file_path,'w')as file:
#     file.write("python is easy to learn")
#     file.write("\n python is a programming language")
# print("file created succefully")

# file_path = "example.txt"
# with open(file_path, 'r') as file:
#     content = file.read()
# print(f"content of'{file_path}':\n{content}")

#library management system
#task 1
#note the features first eg:book add ,view,issue,return -idhinokke oro function ,field means book id ,book name ,author
#create books first
books={
    101:{
        "title":"python basics",
        "author":"vip1",
        "available_status":True

    },
    102:
        {
            "title":"python advance",
            "author":"vip2",
            "available_status":True
        }
}
#view books
def view_books():
    print("books list:")
    for book_id,details in books.items():
        print("book_id",book_id)
        print("title",details["title"])
        print("author",details["author"])
        if details["available_status"]:
            print("available")
        else:
            print("not available")
view_books()
def add_book():
    book_id=int(input("enter the book:"))
    title=input("enter the title")
    author=input("enter the author")
    books[book_id]={
        "title":title,
        "author":author,
        "Available":True
    }
print("book added successfully")
add_book()
def issue_book():
    book_id=int(input("enter the book_id to issue"))
    if book_id in books:
        if books[book_id]["available_status"]:
            books[book_id]["available_status"]=False
            print("book issued successfully")
        else:
            print("book is already issued")
    else:
        print("book not found")
issue_book()
def return_book():
    book_id=int(input("enter the book_id to issue"))
    if book_id in books:
        if books[book_id]["available_status"]:
            books[book_id]["available_status"]=True
            print("book issued successfully")
        else:
            print("book is already issued")
    else:
        print("book not found")
while True:  # idh kodthaaalum mainlekk maari automatically print cheyyu
    print("choose the choice:")
    print("1.add,2.view,3.issue,4.return")
    choice=int(input("enter the choice:"))
    if choice==1:
        add_book()
    elif choice==2:
        view_books()
    elif choice==3:
        issue_book()
    elif choice==4:
        return_book()
    else:
        print("choose the crct choice")

    
# import json 
# import os
# library_file="library_data.json"
# def load_library():
#     if not os.path.exists(library_file):
#         return{}
#     try:
#         with open(library_file,"r")as file:
#             return json.load(file)
#     except Exception as e:
#         print(f"error loading library data:{e}")
#         return{}
# #task 2
# def save_library(library):
#     try:
#         with open(library_file,"w")as file:
#             json.dump(library,file)
#     except Exception as e:
#         print(f"error saving llibrary data:{e}")
# #task3
# # Function to add a book to the library
# def add_book(library, title, author, quantity):
#     if title in library:
#         print("Book already exists. Updating the quantity.")
#         library[title]['quantity'] += quantity
#     else:
#         library[title] = {'author': author, 'quantity': quantity, 'borrowed_by': None}

#     save_library(library)
#     print(f"Book '{title}' added successfully!")
# #task4
# # Function to view all books in the library
# def view_books(library):
#     if not library:
#         print("The library is empty.")
#         return

#     for title, details in library.items():
#         status = f"Available ({details['quantity']})" if not details['borrowed_by'] else f"Borrowed by {details['borrowed_by']}"
#         print(f"Title: {title}, Author: {details['author']}, Status: {status}")
# #task5
# # Function to borrow a book from the library
# def borrow_book(library, title, borrower_name):
#     if title not in library:
#         print("Book not found in the library.")
#         return

#     if library[title]['quantity'] == 0:
#         print(f"All copies of '{title}' are currently borrowed.")
#         return

#     if library[title]['borrowed_by']:
#         print(f"The book '{title}' is currently borrowed by {library[title]['borrowed_by']}.")
#         return

#     library[title]['quantity'] -= 1
#     library[title]['borrowed_by'] = borrower_name

#     save_library(library)
#     print(f"'{title}' has been borrowed by {borrower_name}.")
# #task6
# def return_book(library,title):
#     if title not in library:
#         print("book not found in library")
#         return
#     if not library[title]["borrowed_by"]:
#         print(f"the book{title}was not borrowed")
#         return 
#     library[title]["quantity"]+=1
#     borrower_name=library[title]["borrowed by"]
#     library[title]["borrowed by"]=None
#     save_library(library)
#     print(f"{title}has beeen returned by {borrower_name}")
        
# #task 7
# def main():
#     library=load_library()
#     while True:
#         print("\n Library managment system")
#         print("1.add books")
#         print("2.view books")
#         print("3.borrow books")
#         print("4.return books")
#         print("5.exit")
#         choice=input("enter the choice:")
#         if choice=="1":
#             title=input("enter THE BOOK TITLE:")
#             author=input("enter the author name:")
#             try:
#                 quantity=int(input("enter the quantity of the book:"))
#                 add_book(library,title,author,quantity)
#             except ValueError:
#                 print("invalid input for quantity")
#         elif choice=="2":
#             view_books(library)
#         elif choice=="3":
#             title=input("enter THE BOOK TITLE:")
#             borrowed_name=input("enter the name:")
#             borrow_book(library,title,borrowed_name)
#         elif choice=="4":
#             title=input("enter THE BOOK TITLE:")
#             return_book(library,title)
#         elif choice=="5":
#             print("existing the system ")
#             break
#         else:
#             print("invalid choice.pls enter no btwn 1 to 5")
# if __name__=="__main__":
#     main()


