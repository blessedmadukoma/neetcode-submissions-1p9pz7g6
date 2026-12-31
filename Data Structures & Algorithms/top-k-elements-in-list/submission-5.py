from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # check if k is < 1 or more than number of distinc elements
        if k < 1 or k > len(set(nums)):
            return []

        return [num for num, count in Counter(nums).most_common(k)]