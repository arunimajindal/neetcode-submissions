class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)

        for current in range(len(temperatures)):
            while stack and temperatures[current] > temperatures[stack[-1]]:
                prev = stack.pop()
                result[prev] = current - prev

            stack.append(current)

        return result