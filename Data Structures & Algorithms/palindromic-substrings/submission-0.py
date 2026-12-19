class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        def expand(L,R):
            res = 0
            
            while L >= 0 and R <= n - 1 and s[L] == s[R]:
                res += 1
                L -= 1
                R += 1

            return res


        total = 0
        for i in range(n):
            L = R = i
            total += expand(L,R)

            L = i
            R = i + 1
            total += expand(L,R)
            
        return total
