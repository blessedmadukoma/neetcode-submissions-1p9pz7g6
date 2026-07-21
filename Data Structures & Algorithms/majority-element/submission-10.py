class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # first, sort the numbers
        nums = sorted(nums)
        print(f"sorted nums: {nums}")

        k = 0 # pointer indicating where we are (starting at index 0)
        counter = 1 # total number of that element in the array

        # get the average
        avg = len(nums) / 2

        # iterate over the entire sorted array
        for i in range(len(nums)):
            # return if the counter for the number at that position i > our avg
            if counter > avg:
                return nums[i]

            print(f"K {k}, val@k {nums[k]} — vs — i {i}, val@i {nums[i]}")
            
            # check if the current number is different from the number at k
            # so we can move to the next number since the sorting is done and they are different
            if nums[i] != nums[k]:
                k+=1
            
            # we may have more of the same number but it isn't yet > avg
            counter+=1
            