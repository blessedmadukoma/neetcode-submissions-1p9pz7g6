class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # first, sort the numbers
        nums = sorted(nums)
        print(f"sorted nums: {nums}")

        k = 0 # pointer indicating where we are (starting at index 0)
        counter = 1 # total number of that element in the array

        avg = len(nums) / 2

        for i in range(len(nums)):
            if counter > avg:
                return nums[i]

            print(f"K {k}, val@k {nums[k]} — vs — i {i}, val@i {nums[i]}")
            if nums[i] != nums[k]:
                k+=1
            
            # else:
            counter+=1
            