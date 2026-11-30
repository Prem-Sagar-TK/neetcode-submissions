class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        uniq = sorted(set(nums))
        seq = 1
        best = 1
        for i in range(len(uniq) - 1):
            if uniq[i] + 1 == uniq[i + 1]:
                seq += 1
                best = max(best, seq)
            else:
                seq = 1
        return best