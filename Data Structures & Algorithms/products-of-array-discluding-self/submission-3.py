class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # let's get the prefix
        prefix = [1] * len(nums)
        for i in range(len(nums)):
            if i - 1 >= 0:
                prefix[i] = prefix[i-1] * nums[i-1]        
        suffix = [1] * len(nums)
        for i in range(len(nums), -1, -1):
            if i + 1 < len(nums):
                suffix[i] = suffix[i+1] * nums[i+1]
        for i in range(len(nums)):
            nums[i] = prefix[i] * suffix[i]
        return nums