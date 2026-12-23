class MyQueue:
    in_stack = list()
    out_stack = list()

    def __init__(self):
        self.in_stack = []
        self.out_stack = []
        

    def push(self, x: int) -> None:
        self.in_stack.append(x)
        

    def pop(self) -> int:
        if len(self.out_stack) > 0:
            return self.out_stack.pop()
        while len(self.in_stack) > 0:
            self.out_stack.append(self.in_stack.pop())
        return self.out_stack.pop()

    def peek(self) -> int:
        if len(self.out_stack) > 0:
            a = self.out_stack.pop()
            self.out_stack.append(a)
            return a
        a = self.pop()
        self.out_stack.append(a)
        return a

        

    def empty(self) -> bool:
        return len(self.in_stack) == 0 and len(self.out_stack) == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()