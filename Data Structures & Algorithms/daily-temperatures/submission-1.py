class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []

        for i, temp in enumerate(temperatures):
            

            while stack and temp > stack[-1][0]:
                #pop logic
                popped_temp, popped_index = stack.pop()
                result[popped_index] = i - popped_index 
            
            stack.append((temp, i))
        return result
                 
"""
First-time solution

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):
            # 1. while stack is not empty AND temp > top's temperature:
            while stack and temp > stack[-1][0]:
                #pop the top, write result[popped index] = i - popped index
                top_temp, top_index = stack.pop()
                result[top_index] = i - top_index
            # 2. push (temp, i)
            stack.append((temp,i))
        return result      
"""
