# Linkedlist ordered (data is sorted) question
# Node -> data + pointer to next node

class Node:
    # PUBLIC data : INTEGER
    # PUBLIC nextNode : INTEGER
    def __init__(self, d, n):
        self.data = d
        self.nextNode = n

LinkedList = [Node(0, -1), Node(0, 6), Node(35, -1), Node(11, 7), Node(30, 2), Node(7, 3), Node(0, 0), Node(15, 4)]
startPointer = 5
emptyList = 1

def outputNodes(LinkedList, startPointer):
    ptr = startPointer
    while ptr != -1:
        print(LinkedList[ptr].data)
        ptr = LinkedList[ptr].nextNode

# outputNodes(LinkedList, startPointer) 
# outputNodes(LinkedList, emptyList)       

def orderedInsertion(val):
    global startPointer, LinkedList, emptyList
    
    # check if free list is empty
    if emptyList == -1:
        print("No empty nodes")
        return False
    
    curr = emptyList
    LinkedList[curr].data = val
    emptyList = LinkedList[emptyList].nextNode
    
    if startPointer == -1:
        startPointer = curr
        LinkedList[curr].nextNode = -1
        print("Linkedlist was empty, so added")
        return True
            
    # traversing using two pointers
    prev = -1
    ptr = startPointer
    while ptr != -1:
        if prev == -1 and LinkedList[ptr].data >= val:
            LinkedList[curr].nextNode = startPointer
            startPointer = curr
            print("Inserted at beginning")
            return True
        
        if prev != -1 and LinkedList[prev].data <= val and LinkedList[ptr].data >= val:
            LinkedList[prev].nextNode = curr
            LinkedList[curr].nextNode = ptr
            print("Inserted in between")
            return True
        
        prev = ptr
        ptr = LinkedList[ptr].nextNode
    
    
    LinkedList[prev].nextNode = curr
    LinkedList[curr].nextNode = -1
    print("Inserted at end")
    return True

    

outputNodes(LinkedList, startPointer)
orderedInsertion(13)    
outputNodes(LinkedList, startPointer)
orderedInsertion(38)    
outputNodes(LinkedList, startPointer)
orderedInsertion(4)    
outputNodes(LinkedList, startPointer)
orderedInsertion(4)    