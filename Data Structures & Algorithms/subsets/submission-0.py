class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        def dfs(start, res, path):

            # no base case here
            res.append(path[:])

            # then go over the rest of the array
            for  i in range (start, len(nums)):
                path.append(nums[i])
                dfs(i+1, res, path)
                path.pop() # vvi after dfs ends

            return


        res = []

        path = []
        dfs(0, res, path)

        return res
