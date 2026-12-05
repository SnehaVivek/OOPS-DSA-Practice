# Tuples in Python practice

t=tuple()
print(type(t))

numbers=tuple([1,2,3,4,56,7])
print(numbers)

mixed = tuple([1,4,"New", True, False])
print(mixed)

# Concatentation of two tuples
concat=numbers+mixed
print(concat)

# count the elements in the tuples
print(concat.count(1))

# Return the index of the element in the tuples
print(concat.index("New"))

# Unpacking the tuples
abc=(2,4,5,6,7,9,5)
first,*middle,last=abc
print(first)
print(middle)
print(last)


