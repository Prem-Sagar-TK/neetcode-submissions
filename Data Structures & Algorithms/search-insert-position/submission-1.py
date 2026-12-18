class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        if target in nums:
            return nums.index(target)
        elif target > max(nums):
            return len(nums)
        elif target < min(nums):
            return 0
        else:
            idx=0
            i=0
            while target > nums[i]:
                idx+=1
                i+=1
            return idx