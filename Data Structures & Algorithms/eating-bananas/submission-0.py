class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        ans = hi

        while lo <= hi:
            k = (lo + hi) // 2
            hours = 0
            for p in piles:
                hours += (p + k - 1) // k    # hours for this pile, rounded up

            if hours <= h:
                ans = k         # k works, try slower
                hi = k - 1
            else:
                lo = k + 1      # too slow, go faster

        return ans