from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # check if k is < 1 or more than number of distinc elements
        if k < 1 or k > len(set(nums)):
            return []

        most_frequent = Counter(nums).most_common(k)
        return [num for num, count in most_frequent]