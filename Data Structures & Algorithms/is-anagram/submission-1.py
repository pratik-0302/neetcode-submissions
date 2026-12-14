from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1 = sorted(list(s))
        t1 = sorted(list(t))
        
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            if s1[i] != t1[i]:
                return False
        return True
        