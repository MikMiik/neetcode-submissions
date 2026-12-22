class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1
        s = 0
        while (l < r and s != target):
            s = numbers[l] + numbers[r]
            if (s == target): return [numbers[l],numbers[r]]
            if (s > target):
                r -= 1
            else:
                l += 1



