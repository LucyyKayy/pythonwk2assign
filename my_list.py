# Create an empty list
my_list = []

# Ask user for 4 numbers to append
for i in range(4):
    num = int(input(f"Enter number {i+1}: "))
    my_list.append(num)

# Insert 15 at the second position (index 1)
my_list.insert(1, 15)

# Extend with another list
my_list.extend([50, 60, 70])

# Remove the last element
my_list.pop()

# Sort in ascending order
my_list.sort()

# Find and print the index of 30
if 30 in my_list:
    index_of_30 = my_list.index(30)
    print("List:", my_list)
    print("Index of 30:", index_of_30)
else:
    print("30 is not in the list")
