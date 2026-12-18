# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        left = 0
        right = n
        middle = n
        for i in range (n):
            if  guess(middle) == 0:
                return middle
            elif guess(middle) == -1:
                right = middle
            elif guess(middle) == 1:
                left = middle
            middle = (left+right)//2
