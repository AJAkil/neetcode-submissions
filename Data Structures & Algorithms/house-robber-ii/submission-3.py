class Solution:
    def rob(self, nums: List[int]) -> int:
        N = len(nums)
        memo = {}
        def dfs(i, flag):
            if i >= N or ( i == N - 1 and flag):
                return 0
            
            if (i,flag) in memo:
                return memo[(i,flag)]

        # else do the recursion first
            # s, s_flag = dfs(i+1, flag)
            # t, t_flag  = dfs(i+2, i==0 or flag)
            # t = nums[i] + t
            # if s > t:
            #     memo[i] = (s, s_flag)
            # else:
            #     memo[i] = (t, t_flag)

            memo[(i,flag)] = max(dfs(i+1, flag), nums[i] + dfs(i+2, i==0 or flag))

            return memo[(i,flag)]

        return dfs(0, False)

        