import bisect
class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        able=[]
        for i in nums:
            place=bisect.bisect_left(able,i)
            if place==len(able):
                able.append(i)
            else:
                able[place]=i
            if len(able)>=3:
                return True
        return False
            