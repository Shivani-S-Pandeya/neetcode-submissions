class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {"+", "-", "/", "*"}
        stack = []
        for ch in tokens:

            if ch in operators:
                pop1 = stack.pop() #goes on right (last in stack)
                pop2 = stack.pop() # goes on left (last but one in stack)

                if ch == "+":
                    stack.append(pop2 + pop1)
                elif ch == "-":
                    stack.append(pop2 - pop1)
                elif ch == "*":
                    stack.append(pop2 * pop1)
                elif ch == "/":
                    stack.append(int(pop2/pop1))
            else:
                num = int(ch)
                stack.append(num)
        return stack[-1]

"""
First Solution
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {"+", "-", "/", "*"}
        stack = []
        for ch in tokens:
            if ch not in operators:
                stack.append(int(ch))
            else:
                pop_1 = stack.pop()
                pop_2 = stack.pop()
                if ch == "+":
                    stack.append(pop_1 + pop_2)
                elif ch == "-":
                    stack.append(pop_2 - pop_1)
                elif ch == "*":
                    stack.append(pop_1 * pop_2)
                elif ch == "/":
                    stack.append(int(pop_2/pop_1))
        return stack[-1]
"""