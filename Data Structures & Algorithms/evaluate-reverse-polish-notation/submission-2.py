class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        for token in tokens:
            if token not in ['+', '-', '*', '/']:
                stack.append(int(token))

            elif token == '+':
                stack.append(stack.pop() + stack.pop())
            elif token == '-':
                top = stack.pop()
                bef = stack.pop()
                stack.append(bef - top)
            elif token == "*":
                stack.append(stack.pop() * stack.pop())
            elif token == "/":
                top = stack.pop()
                bef = stack.pop()
                stack.append(int(bef / top))
        return stack[-1]        


        