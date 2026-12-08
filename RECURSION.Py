## Recursion
import sys

# factorial function using recursion
print(sys.getrecursionlimit()) 
sys.setrecursionlimit(100)
def factorial(n):
    if n==1:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))

# Some of all Numbers using recusion
def sum_numbers(n):
    if n==1:
        return 1
    else:
        return n+sum_numbers(n-1)
print(sum_numbers(5))

# Counting the number of digits in a number using recusion
def count(n):
    if n==0:
        return 0
    else:
        return 1+count(n//10)
print(count(4859903828))

# Fibonacci series using recurison
def fibonacci(n):
    if n<=1:
        return n
    else:
        return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(8))

# Fibonacci Recursive tree 
f=0 
def fibonacci_tree(n):
    global f
    print("call:"+str(f)+"n:"+str(n))
    f+=1
    if n<=1:
        return n
    else:
        return fibonacci_tree(n-1)+fibonacci_tree(n-2)
print(fibonacci_tree(3))

# Head - Call recursion first then take action
# Tail - Taking action first then calling the recursion 
# Tail take less memory than head recursion because it does not need to store the previous state of the function in the stack.

# Printing from 1 to n using recusion
def print_numbers(n):
    if n==0:
        return n
    else:
        print_numbers(n-1)
        print(n)
print_numbers(8)

# Printing from n to 1 using recusion
def print_reverse_number(n):
    if n==0:
        return n
    else:
        print(n)
        print_reverse_number(n-1)
print_reverse_number(8)

# Check if array is sorted using recusion
def checksort(arr):
    if(len(arr)==0 or len(arr)==1):
        return print("Yes")
    elif (arr[0]<arr[1]):
        return print("No")
    else:
        return print("No")
checksort([2,5,3,7,1,5,8])
# Normal way checking and sorting using 'For' function
class check_and_sort:
    def check(self,a):
        for i in range(len(a)-1):
            if a[i]>a[i+1]:
                return print("Array is not sorted")
        else:
            return print("Array is sorted")
    def sort(self,a):
        for j in range(0,len(a)):
            for i in range(0,len(a)-1-j):
                if a[i]>a[i+1]:
                    a[i],a[i+1] = a[i+1],a[i]
        return print(a)
list5=[2,4,9,7,1,0,8,6,3]
check_and_sort().check(list5)
check_and_sort().sort(list5)
check_and_sort().check(list5)

# Sum of an Array using recursion
def sum_array(arry):
    if (len(arry)==1):
        return arry[0]
    sum_left = sum_array(arry[1:])
    return sum_left + arry[0]
print(sum_array(list5))

# Linear search using recursion 
def linear_recursion(arr,target,index):
    if (len(arr)==index):
        return False
    if (len(arr)==target):
        return True
    ans = linear_recursion(arr,target,index+1)
    return arr[index]==target or ans
r=[1,4,2,3,6,7,8,4,5,6,0,7]
print(linear_recursion(r,10,6))

# Binary search using recusion
def binary_recursion(arr,target,first,last):
    if(first>last):
        return False
    mid=first+(last+first)//2
    if (arr[mid]==target):
        return True
    if (target>arr[mid]):
        return binary_recursion(arr,target,first+1,last)
    return binary_recursion(arr,target,first,last-1)
list6=[i for i in range(100)]
print(binary_recursion(list6,56,0,100))

# Merge sorting using recursion
def Merge(list8,start,mid,last):
    pass
def MergeSort(list8,start,last):
    if(start>=0):
        return
    mid = start + (last-start)//2
    MergeSort(list8,start,mid)
    MergeSort(list8,mid+1,last)
    Merge(list8,start,mid,last)
    return
l0=[1,5,6,7,3,8,0,2,5]
print(MergeSort(l0,0,len(l0)))

