'''Write a Python script to modify a tuple by adding an element at the end of it.

For inputs with tuple (1, 2, 3) and element 4, the return value should be (1, 2, 3, 4).
Hint: You need to first convert the tuple to another data type, such as a list.'''

number = (1, 2, 3)
# Convert the tuple to a list
number_list = list(number)

# Add the element 4 to the list
number_list.append(4)

# Convert the list back to a tuple
modified_tuple = tuple(number_list)

print("Modified tuple:", modified_tuple)