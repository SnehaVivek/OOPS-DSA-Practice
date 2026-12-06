# Array

# Import array module
import array
arr=array.array('i',[1,2,3,3,5,4,7])
print(arr)


# Linear search in array
def linea_search(arr,target):
    size=len(arr)
    for index in range(size):
        if (arr[index]==target):
            return index
    return -1
mylist = [10,34,56,70,89,47,75,83]
target=89
result=linea_search(mylist,target)
print(result)

## Example:
def linear_search(new_arr,value):
    size = len(new_arr)
    for index in range(0,size):
        if (new_arr[index]==value):
            return index
    return -1
new_arr=[1,1,2,1]
value=1
print(linear_search(new_arr,value))


# Binary search in array
def binary_search(arr,target):
    size = len(arr)
    start = 0
    end = size-1
    while start<=end:
        mid = (start+end)//2
        if(arr[mid]==target):
            return mid
        elif(arr[mid]>target):
            end=mid-1
        elif(arr[mid]<target):
            start=mid+1    
    return -1
list=[1,3,5,7,47,84,90,108]
target=3
print(binary_search(list,target))


# Bubble sort in array
def bubble_sort(arr):
    n=len(arr)
    for passes in range(0,n):
        for j in range(0,n-1-passes):
            if(arr[j]>arr[j+1]):
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
unsorted_arr=[2,5,9,8,7,4,5,3,5,10,1,6]
print(bubble_sort(unsorted_arr))


# Selection sort in array
def selection_sort(arr):
    n=len(arr)
    for i in range(n-1):
        min_index = i
        for j in range(i+1, n):
            if(arr[j] < arr[min_index]):
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr
list2=[2,5,4,9,2,3,2,5,7,4,1,8]
print(selection_sort(list2))


# Insertion sort in array
def insertion_sort(arr):
    n=len(arr)
    for current in range(1,n):
        currentcard=arr[current]
        position=current-1
        while position>=0:
            if (arr[position]>currentcard):
                break
            else:
                arr[position+1]=arr[position]
                position-=1
            arr[position+1]=currentcard
    return arr
list3=[6,3,9,2,1,8,5,4,7]
print(insertion_sort(list3))


       

