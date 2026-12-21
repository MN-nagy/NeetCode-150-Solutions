import operator


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        operands = {'/': operator.truediv, '*': operator.mul, '+': operator.add, '-':operator.sub}

        s = []
        for v in tokens:
            if v in operands:
                right = s.pop()
                left = s.pop()
                s.append(int(operands[v](left, right)))
            else:
                s.append(int(v))

        return s[-1]

