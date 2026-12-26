class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        min_stack = []
        result = [0] * len(temperatures)

        for index in range(len(temperatures) -1 , -1, -1):
            while(min_stack and temperatures[min_stack[-1]] <= temperatures[index]):
                min_stack.pop()

            if min_stack:
                result[index] = (min_stack[-1] - index)

            min_stack.append((index))
        
        return result

