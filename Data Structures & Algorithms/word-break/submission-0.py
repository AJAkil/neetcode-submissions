class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        wordSet = set(wordDict)
        L = max(len(w) for w in wordDict)

        memo = {}
        def dfs(i):
            if i == n:
                return True

            if i in memo:
                return memo[i]

            for j in range(i, min(n, i+L)):
                if s[i:j+1] in wordSet:
                    if dfs(j+1):
                        memo[i] = True
                        return True

            memo[i] = False
            return False


        return dfs(0)