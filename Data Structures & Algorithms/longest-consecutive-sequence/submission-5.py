class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Approach
        # First step is to make a hashset that will check if the number is a start 
        # of a sequence.

        if not nums:
            return 0

        nums_set = set(nums)
        max_seq = 0

        for i in nums_set:
            if i - 1 not in nums_set:
                curr = i
                seq = 1
                while curr + 1 in nums_set:
                    seq += 1
                    curr += 1
                max_seq = max(max_seq,seq)

        return max_seq