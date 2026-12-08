class Solution:
    def climbStairs(self, n: int) -> int:

        cache = {}
        def dfs(i):

            if i >=n:
                return i == n

            # we check cache here
            if i in cache:
                return cache[i]
            
            cache[i] = dfs(i+1) + dfs(i+2)

            return cache[i]

        return dfs(0)


# n = 2
# dfs(0)
# in dfs(0)
# dfs(1) <1> + dfs(2) 1 = 2 cache[0] = 2

# in dfs(1)
# dfs(2) <1> + dfs(3) <0> cached here cache[1] = 1

# in dfs(2) -> 1 
# if 2 >= 2 so we return n == i ()
# in dfs(3)
# if 3 >= 2 so we return n == i (0), made mistakes here returning 1 we dont need it all the time