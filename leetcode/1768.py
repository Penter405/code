class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res=[]
        p1=0
        p2=0
        while True:
            if p1==len(word1) and p2==len(word2):
                break

            if p1==len(word1):
                res.extend(word2[p2:])
                break
            if p2==len(word2):
                res.extend(word1[p1:])
                break
            
            res.append(word1[p1]+word2[p2])
            p1+=1
            p2+=1
        if len(res)==0:
            return ''
        return ''.join(res)