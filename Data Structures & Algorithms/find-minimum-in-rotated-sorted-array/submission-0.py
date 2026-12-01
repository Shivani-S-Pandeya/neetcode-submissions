class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        while l < r:
            m = (l+r) // 2

            if nums[m] > nums[r]:
                l = m + 1 #drop is towards the right of m
            else:
                r = m # case: nums[m] < nums[r] = either nums[m] is the minimum or min is left of m
        
        return nums[l] # when l == r return min; could be nums[r] too