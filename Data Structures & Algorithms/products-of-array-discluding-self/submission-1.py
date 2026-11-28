import math
from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros = nums.count(0)

        if zeros > 1:
            return [0] * len(nums)            # every product includes a zero

        # product of all non-zero numbers, computed once (not inside the loop)
        total = math.prod(x for x in nums if x != 0)

        result = []
        for x in nums:
            if zeros == 1:
                result.append(total if x == 0 else 0)
            else:
                result.append(total // x)     # // keeps it an int, no float issues
        return result