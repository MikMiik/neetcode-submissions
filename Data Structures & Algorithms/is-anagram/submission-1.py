class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)): return False
        o = {}
        for ss in s:
            o[ss] = o.get(ss, 0) + 1
        for tt in t:
            o[tt] = o.get(tt, 0) - 1
            if o[tt] < 0:
                return False
        return True