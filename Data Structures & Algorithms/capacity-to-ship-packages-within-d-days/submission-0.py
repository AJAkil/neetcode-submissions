class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:


        def feasibility(cap, days, weights):
            days_taken = 1
            load = 0
            for w in weights:
                if load + w <= cap:
                    load += w
                else:
                    load = 0 #we reset it
                    days_taken += 1 # we just took one day to ship these within the given capcacity	
                    load += w


            return days_taken <= days
		



        L = max(weights) # the heavisetet package has to fit in the ship by itself
        R = sum(weights) # which ships all the things even in worst case of days = 1
        res = R

        while L <= R:
            mid = (L+R)//2
            if feasibility(mid, days, weights):
                res = mid
                # now look for a better one at the  left part of the capacity ranges
                R = mid - 1
            else:
                L = mid + 1

        return res

        