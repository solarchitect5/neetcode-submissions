class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        if (len(set(nums)) != len(nums)):
            return True
        else:
            return False

        # for i in nums:
        #     for j in nums:
        #         if i == j:
        #             return True

        # return False