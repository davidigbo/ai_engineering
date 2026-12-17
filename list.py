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

list = [17, 38, 10, 25, 72] 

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
print("Last element using negative indexing:", last_element)