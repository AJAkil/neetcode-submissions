class Solution:
    def longestPalindrome(self, s: str) -> str:

        n = len(s)


        resL = 0
        residx = 0

        def expand(L,R):
            length = 0
            start = 0
            #print('s')
            while L >= 0 and R <= n-1 and s[L] == s[R]:
                
                start = L
                length = R-L+1

                L -= 1
                R += 1

            return start, length

        for i in range(n):
            # we look at each i one by one
            # we dont know beforehand the substring is an odd or even length palindrome because a string can have both inside of it, we need to check for both cause we dont know before hand
            # odd length
            L = R = i
            start_odd, odd_l_max = expand(L,R)
            #print('s')

            if odd_l_max > resL:
                resL = odd_l_max
                residx = start_odd	

            
            # even length 
            L = i
            R = i + 1
            start_even, even_l_max = expand(L,R)
            
            if even_l_max > resL:
                resL = even_l_max
                residx = start_even
	

            

        return s[residx: residx + resL]

        