class Solution:
    def reverseVowels(self, s: str) -> str:
        s=list(s)
        badind=[]
        bad=[]
        index=-1
        for char in s:
            index+=1
            if char.lower() in "aeiou":
                badind.append(index)
                bad.append(char)
        bad=bad[::-1]
        for guy, place in zip(bad,badind):
            s[place]=guy
        return ''.join(s)