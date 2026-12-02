class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        operations={
            "+" : lambda : stack.append(stack[-2]+stack[-1]),
            "*" : lambda : stack.append(stack[-2]*stack[-1]),
            "-" : lambda : stack.append(stack[-2]-stack[-1]),
            "/" : lambda : stack.append(int(stack[-2]/stack[-1]))
        }
        for i in tokens:
            if i in operations:
                operations[i]()
                del stack[-3:-1]
            else:
                stack.append(int(i))
        return stack[-1]