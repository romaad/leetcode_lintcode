def maxpal(s: str, i: int, odd: bool) -> int:
    l = r = i
    if not odd:
        r = i+1
        if r > len(s) - 1:
            return s[i]
    ret = s[i:i+1]
    while ( l >-1 and r < len(s) and s[l] == s[r] ):
        ret = s[l:r+1]
        l-=1
        r+=1
    return ret
class Solution:

    def longestPalindrome(self, s: str) -> str:
        seq = ""
        for i in range(len(s)):
            ss = maxpal(s, i, True)
            ee = maxpal(s, i, False)
            if len(ss) > len(seq):
                seq = ss
            if len(ee) > len(seq):
                seq = ee
        return seq
