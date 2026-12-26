class Solution:

    import heapq

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for x in nums:
            freq[x] = freq.get(x, 0) + 1

        buckets = [[] for _ in range(len(nums)+1)]

        for x, count in freq.items():
            buckets[count].append(x)

        result = []

        for i in range(len(nums), 0, -1):
            for x in buckets[i]:
                result.append(x)

                if len(result) == k:
                    return result
