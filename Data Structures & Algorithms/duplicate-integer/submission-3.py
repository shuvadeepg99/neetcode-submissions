class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        s=set()

        for c in nums:

            s.add(c)

        if len(s)!= len(nums):
            return True
        else:
            return False      