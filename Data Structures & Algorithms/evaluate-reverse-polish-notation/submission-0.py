class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        opr_set = ('+', '-', '/', '*')

        for token in tokens:
            if token in opr_set:
                first = int(stack.pop())
                second = int(stack.pop())

                if token == '+':
                    ans = (second + first)
                elif token == '-':
                    ans = (second - first)
                elif token == '/':
                    ans = (second / first)
                else:
                    ans = (second * first)
                stack.append(ans)
            else:
                stack.append(token)

        return int(stack.pop())

        