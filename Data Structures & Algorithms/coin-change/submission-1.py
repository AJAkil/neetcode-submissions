class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        memo = {}
        def dfs(T):
            if T == 0:
                return 0
            elif T < 0:
                return float('inf')
            
            if T in memo:
                return memo[T]
            
            # then we track the best choices
            ways = float('inf')

            for c in coins:
                ways = min(ways, 1 + dfs(T - c))

            memo[T] = ways
            return ways

        res = dfs(amount)

        return res if res != float('inf') else -1
        