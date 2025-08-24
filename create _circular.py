
class node:
    def __init__(self,data):
        self.data=data
        self.next=None

class CLL:
    def __init__(self):
        self.head=None
        self.tail=None

    def display(self):
        if self.head is None:
            print("empty list")
            return
        current=self.head
        print(current.data,end=" ")
        while current.next !=self.head:
            current=current.next
            print(current.data,end=" ")

obj1=CLL()
n1=node(10)
obj1.head=n1
obj1.tail=n1
obj1.tail.next=obj1.head

n2=node(20)
obj1.tail.next=n2
obj1.tail=n2
obj1.tail.next=obj1.head
obj1.display()




