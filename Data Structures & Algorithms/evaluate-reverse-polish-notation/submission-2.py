class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])
        stack =[]
        for ch in tokens:
            if ch == "+":
                a = int(stack.pop())
                b = int(stack.pop())
                stack.append(b+a)
            elif ch == "-":
                a = int(stack.pop())
                b = int(stack.pop())
                stack.append(b-a)
            elif ch == "*":
                a = int(stack.pop())
                b = int(stack.pop())
                stack.append(b*a)
            elif ch == "/":
                a = int(stack.pop())
                b = int(stack.pop())
                stack.append(int(b/a))
            else:
                stack.append(ch)
        return stack[0]

