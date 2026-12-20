class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0
        for n in nums:
            i = n
            l = 0
            while (i-1 in nums_set):
                i -= 1
                l += 1
            longest = max(l, longest)
        return longest