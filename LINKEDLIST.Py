# Linked List
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
a=Node(5)
b=Node(3)
c=Node(7)
head = a
a.next = b
b.next = c
print(head.data)
print(head.next.data)

# Traverse in linked list
def printLinkedList(head):
    curr = head
    while curr!=None:
        print(curr.data,end=" ")
        curr = curr.next
print(printLinkedList)

# Insert in the Linked List

# Insertion in the beginning
newNode = Node(4)
newNode.next = head
head = newNode
printLinkedList(head)

# Insertion in the end
newNode = Node(1)
curr = head
while curr.next!=None:
    curr = curr.next
curr.next = newNode
printLinkedList(head)

# Insertion in between the linked list
k=2
newNode = Node(6)
curr = head
for i in range(k-1):
    curr = curr.next
newNode.next = curr.next.next
curr.next = newNode
printLinkedList(head)

# Delete in Linked List

# Deletion from the first 
head = head.next
printLinkedList(head)

# Deletion from the end
curr = head 
while curr.next.next != None :
    curr = curr.next
curr.next = None
printLinkedList(head)

# Deletion in between
k=2
curr = head
for i in range(k-1):
    curr = curr.next
curr.next = curr.next.next
printLinkedList(head)

# Types of Linked List
# Single Linked List - One Direction
# Double Linked List - Two ways Direction
# Circular Linked List - Which is in Loop

# Middle of the linked list 
# 2 cases like even and odd array
class Solution:
    def middleNode(self, head):
        self.curr = head
        l = 0
        # First traversal: Count the nodes
        while self.curr != None:
            self.curr = self.curr.next
            l += 1
        # Reset pointer to head
        self.curr = head
        # Second traversal: Reach the middle node
        for i in range(l // 2):
            self.curr = self.curr.next
        return curr
obj = Solution()
result = obj.middleNode(head)
print("Middle Node:", result.data)

# Removing some data from the linked list
class solution1:
    def removenthfromtheend(self,head,n):
        p1=head
        p2=head
        for i in range(n):
            p2=p2.next
        if p2==None:
            head = head.next
            return head
        while p2.next != None:
            p2=p2.next
            p1=p1.next
        p1.next=p1.next.next
        return head
obj = solution1()
result = obj.removenthfromtheend(head,2)
print("Remove the nth from the end:", result.data)

# Remove the duplicates from the Linked List
# Duplicates dataset
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
a=Node(5)
b=Node(3)
c=Node(7)
d=Node(5)
e=Node(5)
head = a
a.next = b
b.next = c
c.next = d
d.next = e
print(head.data)
print(head.next.data)
# Delete the dulicates
class Solution2:
    def deleteduplication(self, head):
        if head == None or head.next == None:
            return head
        curr = head
        while curr.next != None:
            if curr.data == curr.next.data:
                curr.next = curr.next.next
            else:
                curr = curr.next
        return head
# Create object
obj = Solution2()
result = obj.deleteduplication(head)
print("After removing duplicates:")
printLinkedList(result)

