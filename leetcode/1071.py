class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        sizeof=min(len(str1),len(str2))
        l1=len(str1)
        l2=len(str2)
        for ind in range(sizeof,0,-1):
            if l1%ind==0 and l2%ind==0:
                if str1==str1[:ind]*(l1//ind) and str2==str1[:ind]*(l2//ind):
                    return str1[:ind]
        return ''