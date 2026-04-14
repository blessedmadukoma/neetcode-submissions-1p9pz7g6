class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []
        # constraint 1: the array length must be between 1 and 1000
        if len(nums) < 1 and len(nums) > 1000:
            return
        
        for index, num in enumerate(nums):
            # constraint 2: all array elements must be between 1 and 1000
            if num < 1 and num > 1000:
                return

            ans.append(num)

        for index, num in enumerate(nums):
            ans.append(num)

        return ans
            # print(index, num)
        