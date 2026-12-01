class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score=[]
        scorer = {
            "C" : lambda : score.pop(),
            "D" : lambda : score.append(score[-1]*2),
            "+" : lambda : score.append(score[-1]+score[-2])
        }
        for i in operations:
            if i in scorer:
                scorer[i]()
            else:
                score.append(int(i))
        return sum(score)