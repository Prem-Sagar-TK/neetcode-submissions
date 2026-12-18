class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        maxi=[0]*len(matrix)
        for i in range(len(matrix)):
            maxi[i]=max(matrix[i])
        i=0
        idx = 0
        while i<len(maxi) and target > maxi[i]:
            idx+=1
            i+=1
            
        return target in matrix[idx] if idx < len(maxi) else False