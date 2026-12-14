class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        o = {}
        for i, n in enumerate(nums):
            res = target - n
            if res in o:
                return [o[res], i]
            o[n] = i


