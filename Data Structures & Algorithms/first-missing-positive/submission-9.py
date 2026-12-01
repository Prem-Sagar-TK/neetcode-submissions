class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        if nums[0]==1 and len(nums)==1:
            return 2
        missing=sorted(set(range(1,len(nums)+1)) - set(nums))
        if not missing:
            return max(nums)+1
        return missing[0]
