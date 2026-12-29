class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        map={}


        for k,v in enumerate(nums):

            comp = target - v

            if comp in map:
                return [map[comp], k]
            map[v]=k




            



        