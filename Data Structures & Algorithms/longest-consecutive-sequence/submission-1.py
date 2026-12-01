class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        starting_point = []
        longest = 0
        for num in s:
            if num-1 not in s:
                starting_point.append(num)

        for start in starting_point:
            count = 0
            while start in s:
                start += 1
                count += 1
            longest = max(count, longest)
        return longest 