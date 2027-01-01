class MyQueue:

    [1,2,3,4]

    def __init__(self):
        self.stack = []

    def push(self, x: int) -> None:
        if x:
            self.stack.append(x)

    def pop(self) -> int:
        if not self.empty():
            element = self.stack[0]
            del self.stack[0]
            return element    

        

    def peek(self) -> int:
        if not self.empty():
            return self.stack[0]
     
        

    def empty(self) -> bool:
        return len(self.stack) == 0

        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()