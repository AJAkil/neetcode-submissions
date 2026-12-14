class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        
        N = len(nums)
        memo = {}
        def dfs(to_take, prev):
            if to_take == N:
                return 0

            if (to_take, prev) in memo:
                return memo[(to_take, prev)]

            # skip this to_take index number
            LIS = dfs(to_take+1, prev) # the prev doesnt change here
            
            # the keep path
            if prev == -1 or nums[to_take] > nums[prev]:
                LIS = max(LIS, 1+dfs(to_take + 1, to_take))

            memo[(to_take, prev)] = LIS

            return LIS

        return dfs(0, -1) # since we didnt take anything yet so keep = -1



