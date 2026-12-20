class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if (nums == []): return 0
        nums_set = set(nums)
        longest = 1
        for n in nums:
            i = n
            while (i-1 in nums_set):
                i -= 1
            longest = max(n-i+1, longest)
        return longest