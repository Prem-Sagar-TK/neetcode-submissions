class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        final=[]
        word1=list(word1)
        word2=list(word2)
        if len(word1)<=len(word2):
            for i in range(len(word1)):
                word2.insert(2*i,word1[i])
            return "".join(word2)
        else:
            for i in range(len(word2)):
                word1.insert(2*i+1,word2[i])
            return "".join(word1)