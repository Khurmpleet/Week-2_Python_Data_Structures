#Creating an empty list called my_list 
my_list = []

#Appending values to the empty list 
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)


#Inserting a value to the second position 
my_list.insert(1, 15)


#Extending the list with another list
my_list.extend([50, 60, 70])


#Remove the last element from my_list
del my_list[-1]


#Sort the list in ascending order.
my_list.sort(reverse=False)


#Assigning a variable to the index of 30
index_30 = my_list.index(30)

# Printing the index of 30
print("Index of 30:", index_30)
