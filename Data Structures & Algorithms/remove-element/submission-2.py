class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0

        for i in range(len(nums)):
            # check if the current value is not the val we want removed
            if nums[i] != val:
                # swap whatever value is there
                nums[k] = nums[i]
                # increment/shift K
                k+=1

        return k