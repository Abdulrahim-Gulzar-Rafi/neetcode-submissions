class MinStack:
    minst = list()
    st = list()
    def __init__(self):
        self.minst = []
        self.st = []
        

    def push(self, val: int) -> None:
        self.st.append(val)
        if len(self.minst) == 0 or val <= self.minst[-1]:
            self.minst.append(val)
        

    def pop(self) -> None:
        a = self.st.pop()
        if a == self.minst[-1]:
            self.minst.pop()
        

    def top(self) -> int:
        return self.st[-1]
        

    def getMin(self) -> int:
        return self.minst[-1]
        
