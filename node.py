# Step 1: Create a Node class
class Node:
    def __init__(self, data):
        self.data = data   # stores the data value
        self.next = None   # points to the next node (None = end)
node1 = Node(10)
print(node1.data)   # output: 10
print(node1.next)   # output: None



# This is the way we can make a node
'''the diagram of a node is


                        +--------+--------+
                        |  data  |  next  |
                        +--------+--------+



 '''