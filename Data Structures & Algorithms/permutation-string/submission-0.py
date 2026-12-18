class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        matches = 0
        s1_count = {}
        s2_count = {}
        left = 0
        if len(s1) > len(s2):
            return False
        for i in range(len(s1)):
            s1_count[s1[i]] = s1_count.get(s1[i], 0) + 1
        for right in range(len(s2)):
            s2_count[s2[right]] = s2_count.get(s2[right], 0) + 1
            if right - left + 1 > len(s1):
                s2_count[s2[left]] -= 1
                if s2_count[s2[left]] == 0:
                    del s2_count[s2[left]]
                left += 1
            if right - left + 1 == len(s1):
                if s1_count == s2_count:
                    return True
        return False
