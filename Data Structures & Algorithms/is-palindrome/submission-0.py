class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = []
        for c in s:
            if c.isalnum():
                clean.append(c.lower())
        le=0
        ri=len(clean)-1
        while le<ri:
            if clean[le]!=clean[ri]:
                return False
            le+=1
            ri-=1
        return True