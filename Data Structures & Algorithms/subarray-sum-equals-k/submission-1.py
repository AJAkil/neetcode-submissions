class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        f = {0: 1}
        n = len(nums)
        prefix = [0] *(n+1)
        for i, num in enumerate(nums):
            prefix[i+1] = prefix[i] + num
        
        res = 0

        for i in range(len(prefix)-1):
            curr = prefix[i+1]
            com = curr - k

            res += f.get(com, 0) 

            f[curr] = f.get(curr,0) + 1

        return res