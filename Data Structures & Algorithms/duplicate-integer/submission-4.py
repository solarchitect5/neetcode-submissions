class Solution:
    def hasDuplicate(self, input_list: List[int]) -> bool:
        return (len(set(input_list)) != len(input_list))
