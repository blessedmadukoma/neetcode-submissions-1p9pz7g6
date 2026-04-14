class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new_nums = []
        for num in nums:
            if num in new_nums:
                return True
            # add to the list
            new_nums.append(num)
        return False
         