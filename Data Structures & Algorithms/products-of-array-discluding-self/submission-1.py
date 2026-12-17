class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = range(len(nums))
        res = []
        for i in n:
            l = 0
            r = len(nums) - 1
            pl = pr = 1
            while (l < i):
                pl *= nums[l]
                l += 1
            while (i < r):
                pr *= nums[r]
                r -= 1
            res.append(pr*pl)
        return res