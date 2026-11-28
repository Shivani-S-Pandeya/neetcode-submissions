class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        #push to stack
        self.stack.append(val)

        #push to min_stack; if it's empty
        if not self.min_stack:
            self.min_stack.append(val)
        # or if val is less than or equal to top value of min_stack
        elif val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:       
        #pop from stack
        stack_popped = self.stack.pop()

        # pop from min_stack, if popped from main stack is equal to top value of min_stack
        if stack_popped == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self) -> int:
        # get from main stack. Dont pop; only peek
        return self.stack[-1]

    def getMin(self) -> int:
        # get from min stack. Dont pop; only peek
        return self.min_stack[-1]
        
