class MinStack:

    def __init__(self) -> None:
        self.stack = []
        self.min_stack = []


    def push(self, e):
        self.stack.append(e)
        if not self.min_stack or e <= self.min_stack[-1]: self.min_stack.append(e)

    def pop(self):
        e = self.stack.pop()
        if e == self.min_stack[-1]: self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min_stack[-1]
