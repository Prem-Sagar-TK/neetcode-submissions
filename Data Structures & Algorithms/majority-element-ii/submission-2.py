class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        uniq=sorted(set(nums))
        counts = [i for i in uniq if nums.count(i) > len(nums)//3]
        return counts