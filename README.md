
# 🧩 Singly Linked List in Python

This project demonstrates the implementation of a **Singly Linked List** using Python.  
It covers the creation of nodes, and operations such as **inserting at the beginning**, **inserting at the end**, and **displaying the list**.

---

## 🧱 What is a Node?

A **Node** is the basic building block of a linked list.  
Each node contains:
1. **Data** → holds the value.  
2. **Next** → stores the address (reference) of the next node.

```

+--------+--------+
|  data  |  next  |
+--------+--------+

```

Example:
```

Node(10) → [10 | None]

```

If we connect multiple nodes:

```

[5 | o-] → [10 | o-] → [20 | o-] → [30 | None]

```

---

## 🔗 What is a Linked List?

A **Linked List** is a linear data structure in which elements (nodes) are connected using pointers (links).  
Each node points to the next one, forming a chain-like structure.

### Structure Diagram

```

head
|
v
+--------+--------+    +--------+--------+    +--------+--------+    +--------+--------+
|   5    |   o----+--> |  10    |   o----+--> |  20    |   o----+--> |  30    |  None  |
+--------+--------+    +--------+--------+    +--------+--------+    +--------+--------+

````

---

## ⚙️ Node and LinkedList Classes

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
````

---

## 🔹 Insertion at the Beginning

When inserting a node at the beginning:

1. Create a new node.
2. Point its `next` to the current head.
3. Move the `head` pointer to the new node.

### 📊 Diagram

**Before:**

```
head
  |
  v
+--------+--------+    +--------+--------+
|   10   |   o----+--> |  20    |  None  |
+--------+--------+    +--------+--------+
```

**Insert 5 at Beginning →**

```
head
  |
  v
+--------+--------+    +--------+--------+    +--------+--------+
|   5    |   o----+--> |  10    |   o----+--> |  20    |  None  |
+--------+--------+    +--------+--------+    +--------+--------+
```

### 🧩 Code:

```python
def insert_at_beginning(self, data):
    new_node = Node(data)
    new_node.next = self.head
    self.head = new_node
```

---

## 🔹 Insertion at the End

When inserting at the end:

1. Create a new node.
2. Traverse the list until the last node.
3. Set the `next` of the last node to point to the new node.

### 📊 Diagram

**Before:**

```
head
  |
  v
+--------+--------+    +--------+--------+    +--------+--------+
|   5    |   o----+--> |  10    |   o----+--> |  20    |  None  |
+--------+--------+    +--------+--------+    +--------+--------+
```

**Insert 30 at End →**

```
head
  |
  v
+--------+--------+    +--------+--------+    +--------+--------+    +--------+--------+
|   5    |   o----+--> |  10    |   o----+--> |  20    |   o----+--> |  30    |  None  |
+--------+--------+    +--------+--------+    +--------+--------+    +--------+--------+
```

### 🧩 Code:

```python
def insert_at_end(self, data):
    new_node = Node(data)
    if self.head is None:
        self.head = new_node
        return
    last = self.head
    while last.next:
        last = last.next
    last.next = new_node
```

---

## 🔹 Display the Linked List

```python
def display(self):
    current = self.head
    while current:
        print(current.data, end=" → ")
        current = current.next
    print("None")
```

---

## 🚀 Example Usage

```python
ll = LinkedList()
ll.insert_at_beginning(10)
ll.insert_at_beginning(5)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.display()
```

### 🖥️ Output:

```
5 → 10 → 20 → 30 → None
```

---

## ⏱️ Time Complexity

| Operation           | Complexity | Description                   |
| ------------------- | ---------- | ----------------------------- |
| Insert at Beginning | O(1)       | Only changes the head pointer |
| Insert at End       | O(n)       | Traverses the entire list     |
| Display             | O(n)       | Visits each node once         |

---

## 🧠 Summary

* A **Node** stores data and the address of the next node.
* A **Linked List** is a chain of connected nodes.
* **Insert at Beginning** → O(1)
* **Insert at End** → O(n)
* Useful when frequent insertions/deletions are needed.

---

## 👨‍💻 Author

**Muhammad Danyal Khattana**
📚 *Data Structures & Algorithms Practice Project*

```

 
