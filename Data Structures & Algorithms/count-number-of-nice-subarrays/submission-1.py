class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefix = [0] * (n+1)
        f = {0:1}
        
        for i in range(1, len(prefix)):
            if nums[i-1] % 2 == 1:
                prefix[i] = prefix[i-1] + 1
            else:
                prefix[i] = prefix[i-1]

        
        
        res = 0
        for i in range(len(prefix)-1):
            curr = prefix[i+1]
            com = curr - k

            res += f.get(com, 0) 

            f[curr] = f.get(curr, 0) + 1
        
        return res
