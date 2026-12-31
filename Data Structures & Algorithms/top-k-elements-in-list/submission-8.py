from collections import Counter

class Solution:

  def topKFrequent(self, nums: list[int], k: int) -> list[int]:
    n = len(nums)
    seen = Counter(nums)

    if k < 1 or k > len(seen):
      return []

    buckets = [[] for _ in range(n + 1)]
    for num, freq in seen.items():
      buckets[freq].append(num)

    res = []
    for freq in range(n, 0, -1):
      for num in buckets[freq]:
        res.append(num)
        if len(res) == k:
          return res

    return res
