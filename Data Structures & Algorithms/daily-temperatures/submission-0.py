class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []  #pair:[temp,index]
        result = [0] * len(temperatures)

        for i, temperature in enumerate(temperatures):
            while stack and temperature > stack[-1][0]:
                stackT,stackInd = stack.pop()
                result[stackInd] = i - stackInd

            stack.append([temperature,i])  
        return result

        

            
