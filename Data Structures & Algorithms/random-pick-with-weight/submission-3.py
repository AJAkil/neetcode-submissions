class Solution:

    def __init__(self, w: List[int]):
        total = 0
        self.prefix = []
        for w_ in w:
            total += w_
            self.prefix.append(total)

    def pickIndex(self) -> int:
        target = random.randint(1, self.prefix[-1])

        l, r = 0, len(self.prefix) - 1
        ans = r
        while l <= r:
            mid = (l+r)//2
            p = self.prefix[mid]

            # 1 2 3 and prefix is 1 3 6 and say target = 4, i need to return the first index for which 4 falls in that range, in this case it falls between 3-6 so it would return 2
            if p>= target:
                ans = mid
                r = mid - 1 # why? because there can be a better such first index, say if the prefix sum for 5 6 3 4 -> 5 11 13 17 
            else:
                l = mid + 1
        return ans        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()