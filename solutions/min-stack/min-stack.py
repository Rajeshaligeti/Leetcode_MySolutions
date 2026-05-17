class MinStack:

    def __init__(self):
        self.m=[]

    def push(self, val: int) -> None:
        if not self.m:
            self.m.append((val,val))
        else:
            curr=self.m[-1][1]
            self.m.append((val,min(val,curr)))

    def pop(self) -> None:
        return self.m.pop()

    def top(self) -> int:
        return self.m[-1][0]

    def getMin(self) -> int:
        return self.m[-1][1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()