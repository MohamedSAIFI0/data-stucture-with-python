# Data Structures Library

*A Python implementation of fundamental data structures including Stack, Queue, and Linked List.*

---

## Overview

This project provides **clean, easy-to-use implementations** of three essential data structures that are commonly used in *computer science* and *software development*.

---

## Data Structures

### Stack

A ***Last-In-First-Out (LIFO)*** data structure implementation using Python lists.

#### Methods

- **`push(value)`** - *Add an element to the top of the stack*
- **`pop()`** - *Remove and return the top element*
- **`peek()`** - *View the top element without removing it*
- **`is_empty()`** - *Check if the stack is empty*
- **`size()`** - *Get the number of elements in the stack*
- **`print_stack()`** - *Display all elements from top to bottom*

#### Example Usage
```python
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
print(stack.peek())  # Output: 3
stack.pop()          # Returns: 3
print(stack.size())  # Output: 2
```

---

### Queue

A ***First-In-First-Out (FIFO)*** data structure implementation using Python lists.

#### Methods

- **`enqueue(item)`** - *Add an element to the rear of the queue*
- **`dequeue(item)`** - *Remove and return the front element*
- **`peek()`** - *View the front element without removing it*
- **`is_empty()`** - *Check if the queue is empty*
- **`size()`** - *Get the number of elements in the queue*
- **`print_items()`** - *Display all elements in the queue*

#### Example Usage
```python
queue = Queue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
print(queue.peek())     # Output: 1
queue.dequeue()         # Returns: 1
print(queue.size())     # Output: 2
```

---

### Linked List

A **singly linked list** implementation with various operations for *node manipulation*.

#### Methods

- **`append(data)`** - *Add a node at the end of the list*
- **`prepend(data)`** - *Add a node at the beginning of the list*
- **`insert_after(prev_data, new_data)`** - *Insert a node after a specific value*
- **`delete_node(value)`** - *Remove a node with the specified value*
- **`search(value)`** - *Check if a value exists in the list*
- **`reverse()`** - *Reverse the linked list in place*
- **`get_length()`** - *Get the number of nodes in the list*
- **`display()`** - *Print all nodes in the list*

#### Example Usage
```python
ll = LinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
ll.display()              # Output: 1->2->3->None
ll.prepend(0)
ll.insert_after(2, 2.5)
ll.display()              # Output: 0->1->2->2.5->3->None
print(ll.search(2))       # Output: True
ll.reverse()
ll.display()              # Output: 3->2.5->2->1->0->None
```

---

## Implementation Details

- **Stack**: Uses Python's built-in list with *append/pop* operations for **O(1)** time complexity
- **Queue**: Uses Python's list with *append/pop(0)* operations (*Note: dequeue is **O(n)** - consider using `collections.deque` for better performance*)
- **Linked List**: Custom **Node-based** implementation with **O(1)** prepend and **O(n)** append operations

---

## Known Issues

⚠️ **Queue's** `dequeue()` method takes an unused `item` parameter that should be removed

⚠️ **Linked List's** `reverse()` method has a bug: `current=prev` should be `current=next`

---

## Future Improvements

- ✨ Add error handling and input validation
- ✨ Implement iterator protocols for Pythonic iteration
- ✨ Add unit tests
- ✨ Optimize Queue using `collections.deque`
- ✨ Add documentation strings (docstrings) to all methods

---

## License

*This project is provided as-is for educational purposes.*