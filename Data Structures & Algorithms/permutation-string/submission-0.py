class Solution:
    from collections import Counter
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        freq = Counter(s1)
        l, r = 0, len(s1)-1

        while r < len(s2):
            if Counter(s2[l:r+1]) == freq:
                print(Counter(s2[l:r+1]), freq)
                return True
            l+=1
            r+=1

        return False
