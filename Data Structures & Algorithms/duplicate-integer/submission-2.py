class Solution:
    def hasDuplicate(self, input_list: List[int]) -> bool:
        if (len(set(input_list)) != len(input_list)):
            return True
        else:
            return False