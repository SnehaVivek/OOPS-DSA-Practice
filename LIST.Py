# List practice 

# The list of names
names=["Alice","Bob","Roy","Sneha","Ria","Alice"]

# Print the list elements
print(names)
print(names[2])
print(names[-1])

# Change the element from the list
names[2]="Varun"

# To add an element to the list
names.append("Yash")

# To remove an element from the list
names.remove("Bob")
print(names)

# Remove the last element from the list
new_names=names.pop()
print(new_names)

# Count the number of elements in the list
print(names.count("Alice"))

# To reverse the list
names.reverse()

# To clean the entire list
clean_names=names.clear()
print(clean_names)

# Slicing the list 
numbers=[1,2,3,4,5,8,6,7,10]
print(numbers[2:6])
print(numbers[5:])
print(numbers[::2])   # Jump 2 steps
print(numbers[::-1])  # Reverse one step

# To print along the index of the list
for index, numbers in enumerate(numbers):
    print(index,numbers)

# Square of every number in the list
list=[]
for x in range(10):
    list.append(x**2)
print(list)

# Create a list of even numbers using list comprehension
even_numbers=[n for n in range (20) if n%2==0]
print(even_numbers)

# Sets in Python practice
num=set([1,3,4,5,6,9])
print(num.add(46))

# Union of two sets 
s1={1,2,3,45,67}
s2={68,47,35,2,3}
print(s1.union(s2))

# Intersection of two sets
print(s1.intersection(s2))

# Symetric difference of two sets
print(s1.symmetric_difference(s2))

# check sets 
print(s1.issubset(s2))
print(s1.issuperset(s2))



