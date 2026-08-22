####### Day 10 - Dictionaries #######
# sample = {}
# print(sample)
# print(type(sample))

# dic = {1:"today is monday",2:"start the session",3:"how is the ssion"}
# print(dic)
#clear
# data = {
#     1:"hi",
#     2:(5,2,77),
#     3:"apple is fruite",
#     4:"hi"
# }
# data.clear()
# print(data)

#copy
# data1 = {
#     "u1":"u1@123",
#     "u2":"u2@123",
#     "u3":"u3@123",
#     "u4":"u4@123"
# }
# data_dup = data1.copy()
# print(data_dup)
# data_dup.clear()
# print(data_dup)
# print(data1)

# get
# data1 = {
#     "u1":"u1@123",
#     "u2":"u2@123",
#     "u3":"u3@123",
#     "u4":"u4@123"
# }
# data2 =data1.get("u2")
# print(data2)

#keys : values : items
# data1 = {
#     "u1":"u1@123",
#     "u2":"u2@123",
#     "u3":"u3@123",
#     "u4":"u4@123"
# }

# print(data1.keys())
# print(data1.values())
# print(data1.items())
    
#data conversion to dict

# data3 =[(1,"apple"),(2,"banana"),(3,"mango"),(4,"grape")]
# data4 = dict(data3)
# print(data4)
# print(type(data4))

#Update
# data1 = {
#     "u1":"u1@123",
#     "u2":"u2@123",
#     "u3":"u3@123",
#     "u4":"u4@123"
# }
# data = {
#     1:"hi",
#     2:(5,2,77),
#     3:"apple is fruite",
#     4:"hi"
# }
# data1.update(data)
# print(data1)

#get
# data1 = {
#     "u1":"u1@123",
#     "u2":"u2@123",
#     "u3":"u3@123",
#     "u4":"u4@123"
# }
# data2 = data1.get("u1")
# print(data2)
# print(data1["u3"])

#pop
# data1 = {
#     "u1":"u1@123",
#     "u2":"u2@123",
#     "u3":"u3@123",
#     "u4":"u4@123"
# }
# # print(data1.pop("u1"))
# obj = data1.pop("u1")
# print(obj)

# data1 = {
#     "u1":"u1@123",
#     "u2":"u2@123",
#     "u3":"u3@123",
#     "u4":"u4@123"
# }
# data1["u2"] = ["w2@123456"]
# print(data1)
# data1["u5"] = [44,"w7@123"]
# print(data1)

# user_name = input("enter the user name: ")
# password = input("enter the password: ")
# user_info = { }
# user_info[user_name] = password
# print(user_info)

##### Dictionary practice completed ####

# # Task 1: Dictionary Update Write Python code to add a new key-value pair to the following dictionary:
# my_dict = {'name': 'python', 'age': 25}
# # my_dict["city"] = ["west godavari"] ##bit change in output for this
# my_dict1 ={"city":"west godavari"}
# my_dict.update(my_dict1)
# print(my_dict)

#Task 2: Dictionary Access Write Python code to access and print the value associated with the key 'price' in the following dictionary:
# product_info = {'name': 'Laptop', 'brand': 'Dell', 'price': 1200}
# product_info1 =product_info.pop("price")
# print(product_info1)

# Task 3: Dictionary Removal Write Python code to remove the key-value pair with the key 'city' from the following dictionary:
# my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
# my_dict.pop("city")
# print(my_dict)

# Task 4: Dictionary Keys Write Python code to print all the keys present in the following dictionary:
# my_dict = {'name': 'python', 'age': 25, 'city': 'Rajahmundry'}
# print(my_dict.keys())

# # Task 5: Dictionary Values Write Python code to print all the values present in the following dictionary:
# my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
# print(my_dict.values())

# Exercise 1: Dictionary Update
# data1 = {
#     "u1":"u1@123",
#     "u2":"u2@123",
#     "u3":"u3@123",
#     "u4":"u4@123"
# }
# data = {
#     1:"hi",
#     2:(5,2,77),
#     3:"apple is fruite",
#     4:"hi"
# }
# data1.update(data)
# print(data1)

# Exercise 2: Dictionary Access
# my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
# print(my_dict.get("name"))

# # Exercise 3: Dictionary Removal Write a Python script that removes a key-value pair from a dictionary.
# my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
# my_dict.pop("age")
# print(my_dict)

# # Exercise 4: Dictionary KeysWrite a Python script that prints all the keys present in a dictionary.
# my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
# print(my_dict.keys())

# # Exercise 5: Dictionary Values Write a Python script that prints all the values present in a dictionary.
# my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
# print(my_dict.values())