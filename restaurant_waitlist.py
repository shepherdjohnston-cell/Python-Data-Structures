class Node:
    """Represents one party in line for seats"""
    def __init__(self, name="", size=0, priority=0):
        self.name = name
        self.size = size
        self.priority = priority
        self.next = None


class Queue:
    """Represents entire waiting list"""
    def __init__(self):
        self.dummy = Node()

    """Add new part to end of list"""
    def append(self, name, size):
        new_node = Node(name, size, priority)

        if not self.dummy.next:
            self.dummy.next = new_node
            return
    
        """Traverse to end of list"""
        current = self.dummy
        
        while current.next:
            """Checks for priority"""
            if new_node.priority < current.next.priority:
                new_node.next = current.next
                current.next = new_node
                return

            current = current.next
        current.next = new_node

