class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        large=max(candies)
        res=[False]*len(candies)
        index=-1
        for data in candies:
            index+=1
            if data+extraCandies<large:
                res[index]=False

            else:
                res[index]=True
        return res