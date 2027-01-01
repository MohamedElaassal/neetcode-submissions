class MinStack:
    def __init__(self):
        self.stack = []
        self.minS = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.stack) < 2:
            self.minS.append(val)
        elif len(self.stack) >= 2  and val < self.minS[-1]:
            self.minS.append(val)
        else: 
            self.minS.append(self.minS[-1])


    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
            self.minS.pop()

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]

    def getMin(self) -> int:
        return self.minS[-1]        
