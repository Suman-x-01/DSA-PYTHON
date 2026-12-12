class Node:
    def __init__(self, data, next=None) -> None:
        self.data = data
        self.next = next


class SinglyLinkedList:
    def __init__(self, head=None) -> None:
        self.head = head

    def insertEnd(self, val: int):
        temp = Node(val)

        if self.head != None:
            t1 = self.head
            while t1.next != None:
                t1 = t1.next
            t1.next = temp
        else:
            self.head = temp

    def insertAtbegning(self, val):
        temp = Node(val)
        if self.head == None:
            self.head = temp
        else:
            n = Node(val, self.head)
            self.head = n

    def deleteNode(self, val):
        if self.head == None:
            return
        if self.head.data == val:
            self.head = self.head.next
            return
        t1 = self.head
        while self.t1.next != None:
            if self.t1.data == val:
                t1.next = t1.next.next
                return
            t1 = self.t1.next

    def printVal(self):
        t1 = self.head
        while t1.next != None:
            print(t1.data)
            t1 = t1.next
        print(t1.data)


obj = SinglyLinkedList()
obj.insertEnd(10)
obj.insertEnd(20)
obj.insertEnd(30)
obj.insertAtbegning(40)
obj.printVal()
print("===========")
obj.deleteNode(40)
obj.printVal()
