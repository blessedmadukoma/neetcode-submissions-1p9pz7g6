class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # use hashmaps for 0(1) lookups
        hashmaps = {}

        for i, num in enumerate(nums):
            difference = target - num
            # check if the difference already exists in the hashmap
            if difference in hashmaps:
                # return both values
                return [hashmaps[difference], i]
            else:
                # store the current element in the map
                hashmaps[num] = i

        # a_list = nums[0]
        # for i, num in enumerate(nums):
        #     if i != 0 and num + a_list == target:
        #         return [0, i]
        