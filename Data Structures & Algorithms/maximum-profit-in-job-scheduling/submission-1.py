class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        n = len(startTime)
        index = list(range(n)) # the index list we need to sort this by start time
        index = sorted(index, key = lambda i: startTime[i])

        memo = { }

        # bsearch works cause we are looking over F F F T T T T and return the first T index here, we can do a linear search it would take O(n) in worst case and it becomes O(logn) per search
        def bsearch(i):
            L, R = i+1, n-1
            ans = n

            while L <= R:
                mid = (L+R)//2
            
                # check the condition
                if startTime[index[mid]] >= endTime[index[i]]:
                    # we found a good answer
                    ans =  mid
                    R = mid - 1 # lets find a better one
                else:
                    L = mid + 1

            return ans

        def dfs(i):
            if i == n:
                # we are at the end of the list so no job is there,
                return 0


            if i in memo:
                return memo[i]


            # what if we didnt take the job?
            res = dfs(i+1)

            # if we take the job we need to find the first j, that has a valid non overlap with the current job i

            j = bsearch(i)

            res = max(res, profit[index[i]] + dfs(j))
            memo[i] = res


            return memo[i]


        return dfs(0)
