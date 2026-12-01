class Solution:

    def __init__(self, w: List[int]):
        self.prefix = [0]
        for w_ in w:
            self.prefix.append(self.prefix[-1] + w_)
            # 1 2 3 -> 0 1 3 6
        

    def pickIndex(self) -> int:
        target = self.prefix[-1] * random.random()
        l, r = 1, len(self.prefix) # since start of prefix sum is 0 and not counted
        ans = l
        while l <= r:
            mid = (l+r)//2 # we take mid index of prefix sum
            p = self.prefix[mid]

            if p >= target:
                ans = mid - 1
                # we keep searching left cause we can find a Better lower bound answer here, we dont need to look at the right, cause if mid works, so will other values at right, we need the 'first' such index 
                r = mid - 1
            else:
                # we just search on the right
                l = mid + 1
        
        return ans
       
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()