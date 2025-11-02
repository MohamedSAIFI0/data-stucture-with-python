
class Node():
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList():

    def __init__(self):
        self.head = None  #Initialize the head as empty

    #if the list is empty, the new node becomes the head
    def append(self, data):
        new_node = Node(data) #Create a new node

        if not self.head:
            self.head = new_node
            return
        #otherwise, traverse the list to find the last node
        current = self.head
        while current.next:   #while current node has a next node
            current = current.next
        
        #set the last node's next pointer to the new node
        current.next = new_node

    

    def get_length(self):
        count = 0
        current = self.head

        while current:
            count+=1
            current = current.next
        
        return count
    
    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def display(self):
        current = self.head
        while current:
            print(current.data, end="->")
            current = current.next
        print("None")

    
    def insert_after(self, prev_data, new_data):
        current = self.head
        while current and current.data != prev_data:
            current = current.next
        if not current:
            print("Node not found!")
            return
        
        new_node = Node(new_data)
        new_node.next = current.next
        current.next = new_node
    
    def delete_node(self, value):

        current = self.head
        
        #Case 1 : empty list
        if not current:
            return 
        
        #Case 2 : deleting head
        if current.data == value:
            self.head = current.next
            return
        
        #Case 3 : deleting middle/end node
        prev = None
        while current and current.data != value:
            prev = current
            current = current.next
        
        if current:
            prev.next = current.next
    

    def search(self, value):
        current = self.head
        while current:
            if current.data == value:
                return True
            current = current.next
        return False
    
    def reverse(self):
        prev = None
        current = self.head

        while current:
            next = current.next
            current.next = prev
            prev = current
            current=prev
        self.head = prev
    
    def display(self):
        current = self.head
        while current:
            print(current.data, end="->")
            current = current.next
        print("None")

        

    

