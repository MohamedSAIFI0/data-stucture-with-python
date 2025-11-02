

class Queue:
    
    def __init__(self):
        self.items = []

    
    def is_empty(self):
        return len(self.items)==0
    
    def enqueue(self, item):
        self.items.append(item)
    

    def dequeue(self, item):
        if not self.is_empty():
            return self.items.pop(0)
        
        else:
            return "Queue is empty"
    

    def peek(self):
        if not self.is_empty():
            return self.items[0]
        else:
            return "Queue is empty"
        
    
    def size(self):
        return len(self.items)
    

    def print_items(self):
        for i in range(len(self.items)):
            print(self.items[i], end="->")
        print("\n")
    