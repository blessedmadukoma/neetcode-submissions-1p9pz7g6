class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for index, element in enumerate(nums):
            number_to_find = target - element

            
            if number_to_find in seen:
                return [seen[number_to_find], index]

            seen[element] = index