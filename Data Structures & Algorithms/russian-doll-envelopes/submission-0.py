class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        envelopes = sorted(envelopes, key = lambda x: (x[0], -x[1]))
        # we need to handle sorting by opposite height order because this makes it possible to avoid cases where the widths are the same but height order is valid, then we dont mistakenly pick up the wrong dolls to enclose the opposite height order keeps the constraint that no circumstances dools of same width are picked, and if there are many, only one off those heights may get picked. this is the reason of using opposite height orders.

        def bsearch(tails, x):
            l, r = 0, len(tails) - 1
            mid = r
            res = mid

            while l <= r:
                mid = (l+r)//2
                
                if x[1] <= tails[mid][1]:
                    res = mid
                    r = mid - 1
                else:
                    l = mid + 1


            return res


        tails = []
        tails.append(envelopes[0])

        for i in range(1, len(envelopes)):
            x = envelopes[i]
            
            if x[1] > tails[-1][1]:
                tails.append(x)
            else:
                p = bsearch(tails, x)
                tails[p] = x # we overwrite it here

        return len(tails)
