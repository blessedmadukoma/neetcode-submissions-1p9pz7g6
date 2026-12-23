class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen_list = []
        for i in range(len(nums)):
            if nums[i] in seen_list:
                return True
            seen_list.append(nums[i])
        return False
        