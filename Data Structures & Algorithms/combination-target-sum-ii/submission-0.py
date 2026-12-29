class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates = sorted(candidates)

        def dfs(start, res,path):
            s = sum(path)
            if s > target:
                return
            elif s == target:
                print(path)
                res.append(path[:])
                return

            # else its smaller we can recurse
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                path.append(candidates[i])
                dfs(i+1, res, path)
                path.pop()


            return 

        res = []
        path = []
        dfs(0,res, path)
        return res