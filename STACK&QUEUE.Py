# Stack and Queue

# Add values in the stack
st = []
st.append(8)
st.append(1)
st.append(6)
st.append(0)
st.append(1)
print(st)

# remove the value 
st.pop()
print(st)
print(st[-1])

# top of the stack
def top(self):
    if len(self.st)==0:
        return -1
    return self.st[-1]

# Size of the stack
def size(self):
    return len(self.st)

# Linked list into class
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class stack:
    def __init__(self):
        self.top() = None
        self.lenght = 0 

    def push(self,x):
        self.lenght+=1
        if self.top is None:
            top = Node(x)
            return
        else:
            newNode =Node(x)
            newNode.next = self.top
            self.top = newNode
    def pop(self):
        if self.top == None:
            return -1
        self.lenght -=1
        x= self.top.data
        self.top = self.top.next
        return x
    def getTop(self):
        if self.top == None:
            return -1
        return self.top.data
    def size(self):
        return self.lenght

