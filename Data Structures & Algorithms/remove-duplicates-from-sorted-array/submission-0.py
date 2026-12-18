class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 1                          # first number is always unique
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]: # different from the one before → new number
                nums[k] = nums[i]      # put it in the next free spot
                k += 1
        return k