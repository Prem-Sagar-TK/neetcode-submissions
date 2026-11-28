import math
from typing import List
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros=nums.count(0)
        if zeros > 1:
            return [0] * len(nums)
        result =[]
        total = math.prod(x for x in nums if x != 0)
        for i in nums:
            if zeros == 1 :
                result.append(total if i == 0 else 0)
            else:
                result.append(total//i)
        return result
        