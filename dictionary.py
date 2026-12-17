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

student = {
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
print("Updated dictionary:", student)

