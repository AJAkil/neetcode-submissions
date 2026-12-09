class Solution:
    def rob(self, nums: List[int]) -> int:

        N = len(nums)
        memo = defaultdict(int)
        def dfs(i):
            if i >= N:
                return 0 # cause we dont have any more entries left
            if i in memo:
                return memo[i]
            
            # then the recursive step
            memo[i] = max(dfs(i+1), nums[i] + dfs(i+2))

            return memo[i]

        return dfs(0)

        