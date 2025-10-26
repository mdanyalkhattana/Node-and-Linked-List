class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

#insert_at_beginning

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

#insert_at_end

"""
head
  |
  v
+--------+--------+    +--------+--------+    +--------+--------+
|  10    |   o----+--> |  20    |   o----+--> |  30    |  None  |
+--------+--------+    +--------+--------+    +--------+--------+



After insertion:
 

head
  |
  v
+--------+--------+    +--------+--------+    +--------+--------+    +--------+--------+
|   5    |   o----+--> |  10    |   o----+--> |  20    |   o----+--> |  30    |  None  |
+--------+--------+    +--------+--------+    +--------+--------+    +--------+--------+





"""

def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

#Display linklist
def display(self):
        current = self.head
        while current:
            print(current.data, end=" → ")
            current = current.next
        print("None")

# 🧪 Example usage
ll = LinkedList()
ll.insert_at_beginning(10)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.insert_at_beginning(5)
ll.display()
