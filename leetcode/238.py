#20 min
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        """
        without using the division operation.
        """
        prefix=nums.copy()
        postfix=nums.copy()
        for ind in range(1,len(nums)):
            prefix[ind]*=prefix[ind-1]
        index=len(nums)-1
        for _ in range(len(nums)-2,-1,-1):
            index-=1
            postfix[index]*=postfix[index+1]
        result=[0]*len(nums)
        for ind in range(len(nums)):
            if ind==0:
                result[ind]=postfix[ind+1]
            elif ind==len(nums)-1:
                result[ind]=prefix[ind-1]
            else:
                result[ind]=prefix[ind-1]*postfix[ind+1]
        return result
print(Solution.productExceptSelf(None,[-1,1,0,-3,3]))