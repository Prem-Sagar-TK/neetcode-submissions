class Solution:
    def validPalindrome(self, s: str) -> bool:
        le, ri = 0, len(s) - 1
        while le < ri:
            if s[le] != s[ri]:
                skip_left = s[le+1 : ri+1]
                skip_right = s[le : ri]
                return skip_left == skip_left[::-1] or skip_right == skip_right[::-1]
            le += 1
            ri -= 1
        return True