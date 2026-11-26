class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        left=n
        for ind in range(len(flowerbed)):
            if not flowerbed[ind]:
                if (ind-1<0 or flowerbed[ind-1]==0) and (ind+1>=len(flowerbed) or flowerbed[ind+1]==0):
                    flowerbed[ind]=1
                    left-=1
        return left<=0
                