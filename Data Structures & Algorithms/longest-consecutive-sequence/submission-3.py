class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if (nums == []): return 0
        nums_set = set(nums)
        longest = 1
        for n in nums:
            i = n
            l = 1
            while (i-1 in nums_set):
                i -= 1
                l += 1
            longest = max(l, longest)
        return longest