class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = {}
        for i in nums:
            freqs[i] = freqs.get(i, 0) + 1

        buckets = {i+1:[] for i in range(len(nums))}
        for key, val in freqs.items():
            buckets[val].append(key)
        top_k = []
        i = len(nums)
        while i > 0 and k > 0:
            if buckets[i]:
                k-=len(buckets[i])
            top_k.extend(buckets[i])
            i -= 1
        return top_k