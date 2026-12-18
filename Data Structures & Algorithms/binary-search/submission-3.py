class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if target not in nums:
            return -1
        if len(nums) == 1:
            if target in nums:
                return 0
            else:
                return -1
        left = 0
        right = len(nums)
        middle = 0
        for i in range (len(nums)):
            middle = (left+right)//2
            if nums[middle] == target:
                return middle
            elif nums[middle] > target:
                right = middle
                continue
            elif nums[middle] < target:
                left = middle
                continue