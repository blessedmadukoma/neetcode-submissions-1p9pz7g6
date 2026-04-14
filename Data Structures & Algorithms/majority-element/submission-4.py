class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # threshold stores the minimum number that the majority element should contain 
        threshold = len(nums) / 2
        print(f"Nums: {nums}, Length: {len(nums)}, Threshold: {threshold}")

        # # hashmap to store the number and the count
        # hashmap = {}

        # # start with loop: iterate over each element an count how many times they occur
        # for index, number in enumerate(nums):
        #     # check if the number is in the hashmap, then increase the count
        #     if number in hashmap.keys():
        #         value = hashmap.get(number)
        #         print(f"Current count for {number} is: {value}")
        #         value+=1
        #         hashmap[number] = value
            
        #     else:
        #         hashmap[number] = 1

        # print(hashmap)
        # val = [k for k, v in hashmap.items() if v  > threshold]
        
        # k = int("".join(map(str, val)))
        # return k

        # Second solution to solve in linear time with O(1) space
        keys = set(nums)
        val = [key for key in keys if nums.count(key) > threshold]
        return val[0]

        # # Boyer-Moore Solution: not optimal for small sets
        # candidate = None
        # count = 0
        
        # for num in nums:
        #     print(f"Voting for {num}")
        #     if count == 0:
        #         candidate = num          # new potential majority element
        #         print(f"Candidate: {candidate}")
        #     count += (1 if num == candidate else -1)
        #     print(candidate, count)
        
        # # Because a majority element is guaranteed, no need for second pass
        # return candidate