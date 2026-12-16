
'''import random

secret_number = random.randint(1, 100)

print("Welcome to the Guess the Number game!")
print("I'm thinking of a number between 1 and 100. Can you guess what it is?")

while True:
    guess = int(input("Enter your guess: "))

    if guess > secret_number:
        print("Your guess is too high. Guess again.")

    elif guess < secret_number:
        print("Your guess is too low. Guess again.")

    else:
        print("Congratulations! You guessed the number correctly!")
        break



import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

print("Welcome to the Guess the Number game!")
print("I'm thinking of a number between 1 and 100. Can you guess what it is?")

# Allow the player to guess up to 10 times
for attempt in range(10):
    guess = int(input("Enter your guess: "))

    if guess > secret_number:
        print("Your guess is too high. Guess again.")

    elif guess < secret_number:
        print("Your guess is too low. Guess again.")

    else:
        print("Congratulations! You guessed the number correctly!")
        break

else:
    print("Sorry! You've used all 10 attempts.")
    print("The correct number was:", secret_number)'''

'''Instructions :
Define the list: list = [17, 38, 10, 25, 72], then perform the following actions:

Sort and display the list
Add the element 12 to the list and display the list
Reverse and display the list
Display the index of the element 17
Remove the element 38 and display the list
Display the sublist from the 2nd to the 3rd element
Display the sublist from the beginning to the 2nd element
Display the sublist from the 3rd element to the end of the list
Display the complete sublist of the list
Display the last element using negative indexing.
'''

'''list = [17, 38, 10, 25, 72] 

# Sort and display the list
list_sort = list.sort()
print("Sorted list:", list)

add_element = list.append(12)
print("List after adding 12:", list)

# Reverse and display the list
list_reverse = list.reverse()
print("Reversed list:", list)

# Display the index of the element 17
index_17 = list.index(17)
print("Index of element 17:", index_17)

# Remove the element 38 and display the list
list.remove(38)
print("List after removing 38:", list)

# Display the sublist from the 2nd to the 3rd element
sublist_2_to_3 = list[1:3]
print("Sublist from 2nd to 3rd element:", sublist_2_to_3)

# Display the sublist from the beginning to the 2nd element
sublist_beginning_to_2 = list[:2]
print("Sublist from beginning to 2nd element:", sublist_beginning_to_2)

# Display the sublist from the 3rd element to the end of the list
sublist_3_to_end = list[2:]
print("Sublist from 3rd element to end:", sublist_3_to_end)

# Display the complete sublist of the list
complete_sublist = list[:]
print("Complete sublist of the list:", complete_sublist)

# Display the last element using negative indexing
last_element = list[-1]
print("Last element using negative indexing:", last_element)'''

'''Instructions :
Create a dictionary named student with the following keys and values:

  name: "Alice"
  age: 21
  major: "Data Science"
Access and print the value associated with the key name.
Print all the keys in the dictionary.
Print all the values in the dictionary.
Update the age to 22.
Add a new key-value pair: graduation_year: 2025.
Print the updated dictionary.'''

'''student = {
    "name": "Alice",
    "age": 21,
    "major": "Data Science"
}

# Access and print the value associated with the key name
print("Name:", student["name"])

# Print all the keys in the dictionary
print("Keys:", list(student.keys()))

# Print all the values in the dictionary
print("Values:", list(student.values()))

# Update the age to 22
student["age"] = 22

# Add a new key-value pair: graduation_year: 2025
student["graduation_year"] = 2025

# Print the updated dictionary
print("Updated dictionary:", student)'''


'''Instructions :
Create two sets: set1 = {1, 2, 3, 4, 5} and set2 = {4, 5, 6, 7, 8}.
Compute and print the union of set1 and set2.
Compute and print the intersection of set1 and set2.
Compute and print the difference between set1 and set2.
Compute and print the symmetric difference between set1 and set2. '''


set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

# Compute and print the union of set1 and set2
union_set = set1.union(set2)
print("Union of set1 and set2:", union_set)

# Compute and print the intersection of set1 and set2
intersection_set = set1.intersection(set2)
print("Intersection of set1 and set2:", intersection_set)

# Compute and print the difference between set1 and set2
difference_set = set1.difference(set2)
print("Difference of set1 and set2:", difference_set)

# Compute and print the symmetric difference between set1 and set2
symmetric_difference_set = set1.symmetric_difference(set2)
print("Symmetric difference of set1 and set2:", symmetric_difference_set)