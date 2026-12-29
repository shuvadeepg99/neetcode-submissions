class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]*len(nums)

        pref = 1
        post =1

        res[0]=pref

        for i in range(1,len(nums)):

            res[i]=pref*nums[i-1]
            pref *= nums[i-1]
        
        for i in range(len(nums)-2,-1,-1):
            res[i]*=post*nums[i+1]
            post*= nums[i+1]

        return res
        