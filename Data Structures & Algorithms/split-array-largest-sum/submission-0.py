class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:

        def feasible(largest):
            curr_sum = 0 # to track the current sum
            subarray = 1
            for num in nums:
                
                if curr_sum + num > largest:
                    subarray += 1
                    curr_sum = 0

                curr_sum += num

            return subarray <= k # the constraint that a subarray has to be == k



        L = max(nums)
        R = sum(nums)
        res = R
        while L <= R:
            mid = (L+R)//2
            if feasible(mid):
                res = mid
                R  = mid - 1
            else:
                L = mid + 1

        return res


        