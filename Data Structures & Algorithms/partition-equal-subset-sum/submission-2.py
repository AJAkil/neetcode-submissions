class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)

        if sum(nums) % 2 !=0:
            return False
        memo = {}

        def dfs(i, rem):
            if rem == 0:
                return True # cause if we hit a case where i took an index and out of bound but the last number I took hit the target so we are good
            if rem < 0 or i == n:
                return False


            if (i,rem) in memo:
                return memo[(i,rem)]

            # the recursive case here
            skip = dfs(i+1, rem)
            take = dfs(i+1, rem - nums[i])

            memo[(i,rem)] = skip or take
            
            return memo[(i,rem)]


        return dfs(0, sum(nums)//2)
