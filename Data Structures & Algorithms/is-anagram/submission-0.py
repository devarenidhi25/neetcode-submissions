class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sl = len(s)
        st = len(t)
        if sl != st:
            return False
        count = {}
        for si in s:
            count[si] = count.get(si, 0) + 1
        for ti in t:

            if ti not in count or count[ti] == 0:
                return False
            if count[ti] < 0:
                return False
            count[ti] -= 1
        return True
