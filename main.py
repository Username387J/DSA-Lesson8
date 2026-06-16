#queue
#First In First Outs(FIFO)
#Last In Last Out(LILO)
#enqueue:add a value
#dequeue:remove a value

class Queue:
    def __init__(self):
        self.queue=[]

    def enqueue(self,x):
        self.queue.append(x)

    def dequeue(self):
        if len(self.queue) < 1:
            return None
        return self.queue.pop(0)
    
    def display(self):
        print(self.queue)

    def length(self):
        print("Number of elements in the queue: ",len(self.queue))

#object
q=Queue()
q.enqueue(1)
q.enqueue(8)
q.enqueue(6)
q.enqueue(10)
q.enqueue(36)
q.enqueue(12)

print("Before removing an element")
q.display()
q.length()

q.dequeue()
q.dequeue()
print("After removing an element")
q.display()
q.length()

