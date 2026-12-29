class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen={}
        for k,v in enumerate(nums):

            comp=target-v

            if comp in seen:

                return [seen[comp],k]
            seen[v]=k




        