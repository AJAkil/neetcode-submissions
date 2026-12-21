class Solution:
    def change(self, amount: int, coins: List[int]) -> int:


        memo = {}
        def dfs(i,T):
            if T == 0:
                # we found one unique way to combine things
                return 1

            if T < 0 or i >= len(coins):
                return 0 # we couldnt fgorm a valid way to get to T and reached the end

            if (i,T) in memo:
                return memo[(i,T)]

            # now the conceputal leap.
            # if we dont do take/skip we would be treaking 1-2 and 2-1 as separate ways to take, but they are the same,, so this is where the either or comes from. and we need to track where we are coming from, because, else, if we say have remaining T = 2 and we can take 1 - 1 to get there or 2 to get there but these are different ways not the same state. so we cant only use T = whats left as the state variable here
            res = 0
            skip = dfs(i+1, T)
            take = dfs(i, T - coins[i])

            res = skip + take
            memo[(i,T)] = res
            return res


        return dfs(0, amount)

        