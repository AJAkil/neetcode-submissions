class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0] * len(temperatures)
        s = [] # this is always indices

        for i,x in enumerate(temperatures):
            while s and x > temperatures[s[-1]]:
                ans[s.pop()] = i - s[-1]

            s.append(i)

        return ans
            

        