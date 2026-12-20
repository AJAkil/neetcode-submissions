class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        m, n = len(word1), len(word2)

        memo = {}
        def dfs(i,j):
            if i == m:
                return n - j
            if j == n:
                return m - i

            if (i,j) in memo:
                return memo[(i,j)]

            if word1[i] == word2[j]:
                memo[(i,j)] = dfs(i+1,j+1)
            else:
                # insert
                insert = 1 + dfs(i,j+1) # cause inserted _ and word2[j] matches i still stays with word1
                delete = 1 + dfs(i+1,j) #we just kind of skip over that word is gone so it costs1
                replace = 1 + dfs(i+1,j+1)

                memo[(i,j)] = min(insert, delete, replace)


            return memo[(i,j)]

        return dfs(0,0)