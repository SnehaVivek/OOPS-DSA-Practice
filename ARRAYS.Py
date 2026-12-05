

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

