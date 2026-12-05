#From my trace, The slower way is to check each speed; the faster is binary search where the min ever speed will always be 1 and max speed will be the max in the list. Review your trace to get the idea
import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        min_speed = 0
        while l <= r:
            m = (l + r) // 2
            total_time = 0
            for bananas in piles:
                total_time += math.ceil(bananas/m)
            if total_time <= h: #record the min speed here (before moving it) since this is the best so far
                min_speed = m
                r = m - 1 #go slower
            elif total_time > h:
                l = m + 1 #go faster
        return min_speed


"""
First time solution:
import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_speed = float('inf')
        l = 1
        r = max(piles)

        while l <= r:
            total = 0
            m = (l + r) // 2
            for banana in piles:
                hours = math.ceil(banana/m)
                total += hours
            if total <= h:
                min_speed = min(min_speed, m)
                r = m - 1 #try a slower speed
            else:
                l = m + 1 #try faster speed
        return min_speed 

"""