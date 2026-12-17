from collections import Counter
class FreqStack:


    def __init__(self):
        self.stack=[]

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> int: 
        c = Counter(reversed(self.stack))
        maxi = max(c, key=c.get)
        self.stack.reverse()
        self.stack.remove(maxi)
        self.stack.reverse()
        return maxi


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()