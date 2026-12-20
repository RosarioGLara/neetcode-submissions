class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Approach:
        # For i in each nums
        # perform res = target - i
        # if res already found, then return indexes
        # otherwise continue traversing

        inspected = {}
        for i in range(len(nums)):
            res = target - nums[i]
            if res in inspected.keys():
                return [inspected[res], i]
            inspected[nums[i]] = i
        return []