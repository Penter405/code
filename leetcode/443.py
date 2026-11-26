#21 min
class Solution:
    def compress(self, chars: list[str]) -> int:
        last=None
        res=0
        repeat=0
        ind=0
        for char in chars:
            if last==None or last==char:
                repeat+=1
            else:
                res+=1
                chars[ind]=last;ind+=1
                if repeat!=1:
                    for c in str(repeat):
                        chars[ind]=c;ind+=1
                while repeat!=0:
                    repeat//=10
                    res+=1
                repeat=1
            last=char
        res+=1
        chars[ind]=last;ind+=1
        if repeat!=1:
            for c in str(repeat):
                chars[ind]=c;ind+=1
        while repeat!=0:
            repeat//=10
            res+=1
        for _ in range(len(chars)-ind):
            chars.pop()
        return res