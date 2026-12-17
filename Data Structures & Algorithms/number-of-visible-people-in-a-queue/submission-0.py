class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        s = []
        n = len(heights)
        res = [0] * n

        for i, x in enumerate(heights):
            while s and x > heights[s[-1]]: # we maintain a decreasing stack
                res[s.pop()] += 1

            if s:
                res[s[-1]] += 1 # we keep the element on stack, but since this is still visible we add 1 to the counter
            
            s.append(i)


        return res
