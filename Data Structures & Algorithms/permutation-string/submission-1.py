class Solution:
    from collections import Counter
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        freq = Counter(s1)
        l, r = 0, len(s1)-1
        freq2 = Counter(s2[l:r+1])

        while r < len(s2):
            if freq2 == freq:
                return True
            freq2[s2[l]] -=1
            if freq2[s2[l]] == 0:
                del freq2[s2[l]]
            l+=1
            r+=1
            if r == len(s2):
                break
            freq2[s2[r]] +=1

        return False
