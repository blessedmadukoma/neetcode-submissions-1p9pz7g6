class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # better approach — hash-data structure (set)
        # seen = set()

        # for i in nums:
        #     if i in seen:
        #         return True
        #     seen.add(i)
        # return False

        # an even better way
        if len(nums) != len(set(nums)):
            return True
        return False
