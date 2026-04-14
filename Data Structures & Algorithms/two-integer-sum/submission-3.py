class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # use hashmaps for 0(1) lookups
        hashmap = {}

        for i, num in enumerate(nums):
            difference = target - num

            if difference in hashmap:
                return [hashmap[difference], i]
            else:
                hashmap[num] = i

        # a_list = nums[0]
        # for i, num in enumerate(nums):
        #     if i != 0 and num + a_list == target:
        #         return [0, i]
        