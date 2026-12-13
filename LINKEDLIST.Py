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


