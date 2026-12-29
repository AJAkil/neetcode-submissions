class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        def dfs(start, res, path, used):
            
            if len(path) == n:
                res.append(path[:])
                return

            for i in range(0, n):
                if not used[i]:
                    path.append(nums[i])
                    used[i] = True

                    dfs(i, res,path,used)
                    path.pop()
                    used[i] = False # reset it for the next branch


            return


        res = [ ]
        path = [ ]
        used = [False] * n

        dfs(0, res,path,used)
        return res
