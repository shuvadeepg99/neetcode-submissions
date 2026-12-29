class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        map={}

        for k,v in enumerate(numbers):


            comp=target-v

            if comp in map:
                return ([map[comp]+1,k+1] if map[comp]<k else [k+1,map[comp]+1])

            map[v]=k

        