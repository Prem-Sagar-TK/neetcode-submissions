class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        a=[]
        for i in s[::-1]:
            a.append(i)
        s[:]=a