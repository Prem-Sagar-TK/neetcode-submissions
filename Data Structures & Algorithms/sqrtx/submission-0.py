class Solution:
    def mySqrt(self, x: int) -> int:
        lo, hi = 0, x
        ans=0
        mid = x//2
        while lo <= hi:
            if mid*mid <= x:
                ans = mid
                lo = mid + 1
            elif mid*mid > x:
                hi = mid -1
            mid = (lo+hi)//2
        return ans