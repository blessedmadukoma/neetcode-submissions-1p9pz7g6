class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # check if k is < 1 or more than number of distinc elements
        if k < 1 or k > len(set(nums)):
            return []

        seen = {} # number: count
        for num in nums:
            seen[num] = seen.get(num, 0) + 1
            # if num in seen:
            #     seen[num] += 1
            # else:
            #     seen[num] = 1
        
        # sort the dict (not using "key..item[1]" sorts by the dict's keys, not the values). Reverse=True is desc
        # sorted_seen = dict(sorted(seen.items(), key=lambda item: item[1], reverse=True))

        # return list(sorted_seen.keys())[:k]

        sorted_seen = sorted(seen.items(), key=lambda item: item[1], reverse=True)

        return [num for num, count in sorted_seen[:k]]