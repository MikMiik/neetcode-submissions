class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        o = {}
        for n in nums:
            o[n] = o.get(n,0) + 1
        sorted_o = sorted(o.items(), key=lambda item: item[1], reverse=True)
        top_k_keys = [sorted_o[0] for sorted_o in sorted_o[:k]]
        return top_k_keys