###### Day-4 Operators practice #########

#1.Arithmetic Operator

# #(+)
# num_1 = 32
# num_2 = 33
# total = num_1+num_2
# print(total)

# #(-)
# num_1 = 32
# num_2 = 30
# total = num_1-num_2
# print(total)

# #(*)
# num_1 = 12
# num_2 = 55
# total = num_1*num_2
# print(total)

# #(/)
# num_1 = 14
# num_2 = 2
# total = num_1/num_2
# print(total)

# #(//)
# num_1 = 14
# num_2 = 3
# total = num_1//num_2
# print(total)

# #(%)
# num_1 = 14
# num_2 = 3
# total = num_1%num_2
# print(total)

# #(**)
# num_1 = 14
# num_2 = 3
# total = num_1**num_2
# print(total)

#Examples
#(a+b)^2 & (a+b)^3 & (a-b)^2

# value_1=66
# value_2=10
# # result=(value_1+value_2)**2
# # result_1=(value_2+value_1)**3
# # print(result)
# # print(result_1)
# result_2=(value_1-value_2)**2
# print(result_2)

#2.Assignment operators
#(+=)
# price = 499
# price += 2
# print(price)

# #(-=)
# price_1 = 1001
# price_1 -= 2
# print(price_1)

# #(*=) --Task
# price_2 = 59
# price_2 *= 1.5
# print(price_2)

# #(/=) --Task
# price_3 = 59
# price_3 /= 1.5
# print(price_3)

# #(%=) --Task
# price_4 = 59
# price_4 %= 1.5
# print(price_4)

# #(//=) --Task
# price_5 = 59
# price_5 //= 1.5
# print(price_5)

#3.Comparision Operators

# stock_value = 2000
# stock_value_1 = 1999
# print(stock_value == stock_value_1)
# print(stock_value != stock_value_1)
# print(stock_value <= stock_value_1)
# print(stock_value < stock_value_1)
# print(stock_value > stock_value_1)
# print(stock_value >= stock_value_1)

#4.Logical Operator

# user_name = "Sachin"
# password = "Sachin@455"
# print(user_name == "Sachin" and password != "Sachin@455")
# print(user_name == "Sachin" and password == "Sachin@455")
# print(user_name == "Sachin" or password != "Sachin@455")
# print(user_name != "Sachin" or password != "Sachin@455")

# Today_is_Sunday = True
# print(Today_is_Sunday)
# print(not Today_is_Sunday)

# Today_is_Sunday = not True
# print(not Today_is_Sunday)


#5.Identity Operator

# cost = 2333
# a = cost
# cost_1 = 2333
# print(a is cost_1)
# print(a is not cost_1)

# hoop = {1,4,6,"Malli",(2,4,60)}
# print(id(hoop))
# hoop_1 = {1,4,6,"Malli"}
# print(id(hoop_1))
# print(hoop is hoop_1)
# print(hoop is not hoop_1)

# sample_1 = -2      ##### Check this in tomorrow class ######## why it is true for sample 1 and 2 have same value
# print(id(sample_1))
# sample_2 = -2
# print(id(sample_2))
# print(sample_1 is sample_2)

# a = 6**45 
# b = 6**45
# print(a is b)
# print(a is not b)

#6.membership operators

# list_1 = {4,44.55,"apple",(5,8,99)}    #### check in tomorrow class ### why or is not working
# # print("apple" and (5,8,99) in list_1)
# print("mango" or 44.5 in list_1)

#7.Output formating - F-string

# product_cost = 99000
# discount = 10
# result = product_cost*(discount/100)
# # print(result)
# product_cost -= result
# # print(product_cost)

# #print(f"product cost 99000 and discount given {discount}%  product cost after discount RS{product_cost}/-")
# print(f"product cost 99000 \ndiscount given {discount}% \nproduct cost after discount RS{product_cost}/-")

######## Day-4 Types of Operatprs practice completed ######

### Excercise-day4 #####

# #1.Write a Python program to calculate the area of a rectangle using the given
# formula: area = length * width . Take the values of length and width as inputs from
# the user.

# length = float(input("enter the lenght value of rectangle: "))
# Width = int(input("enter the width value of rectangle: "))
# Area = length*Width
# print("Area of rectangle is: ",Area)

# 2.Write a Python program to demonstrate incrementing and decrementing a variable

# num_1 = 45
# num_1 += 33
# print(num_1)  #increment

# num_2 = 45
# num_2 -= 13
# print(num_2)  #decrement

# 3.Write a Python program to convert temperature from Celsius to Fahrenheit. The
# formula for conversion is: F = (C * 9/5) + 32 . Take the temperature in Celsius as input from the user

# temp = float(input("enter the temperature value in celsius: "))
# temp = int(input("enter the temperature value in celsius: "))

# temp_Fahrenheit = (temp * 9/5) + 32

# print(temp_Fahrenheit) ## conversion from Celsius to fahrenheit

# # temp_fa = int(input("enter the temperature value in fahrenheit: "))
# temp_fa = float(input("enter the temperature value in fahrenheit: "))
# temp_cel = (temp_fa - 32) *5/9
# print(temp_cel) ### Conversion from fahrenheit to Celsius

#4.Write a Python program to calculate the simple interest given the principal
# amount, rate, and time (in years)

# principle_amount = 50000
# time = 2 
# rate_of_intrest = 2
# simple_intrest = (principle_amount*time)*(rate_of_intrest/100)
# print (simple_intrest)

# 5.Write a Python program to concatenate two strings and display the result. The
# strings should be taken as input from the user.

# first_name = input("enter the first name: ")
# last_name = input("enter the last name: ")
# full_name = first_name+last_name
# print(full_name)

# 6.Write a Python program to convert a distance from kilometers to miles

# distance_in_KM =float(input("distance value given by KM : "))
# distance_in_Mile = distance_in_KM * 0.621
# print(distance_in_Mile) 


# Questions - 1

# #  Question: What do identity operators ( is  and  is not ) check in Python?
# # a) Value equality
# # b) Memory address identity
# # c) Type equality
# # d) Sequence membership
# # Answer is b) Memory address identity
# #  Question: Which of the following statements is correct for the identity
# # operator  is ?
# # a)  x is y  is True if the values of  x  and  y  are equal.
# # b)  x is y  is True if  x  and  y  refer to the same object.
# # c)  x is y  is True if the type of  x  and  y  is the same.
# # d)  x is y  is True if  x  and  y  are both None.
# Answer is b)  x is y  is True if  x  and  y  refer to the same object.
# #  Question: What do membership operators ( in  and  not in ) check in Python?
# # a) Memory address identity
# # b) Type equality
# # c) Value equality
# # d) Sequence membership
# Answer is d) Sequence membership
# #  Question: Which membership operator is used to check if a value is not
# # present in a sequence?
# # a)  in
# # b)  not in
# Answer is b)  not in

### Coding excercise ###

# 1.Exercise: Create a program that takes user input for their name and age.
# Use formatted strings (f-strings) to print a message welcoming the user and
# stating their age

# student_name = input("enter the name of student: ")
# Student_age = int(input("enter the age of student: "))
# print(student_name)
# print(Student_age)
# print(f"Welcome to {student_name} \nyour age {Student_age} ")

#2.Create a list called  numbers  that contains integers from 1 to 10.

# numbers = [1,2,3,4,5,6,7,8,9,10]
# print(5 in numbers) #Check if the number 5 is in the list.
# print(15 not in numbers) #Check if the number 15 is not in the list





