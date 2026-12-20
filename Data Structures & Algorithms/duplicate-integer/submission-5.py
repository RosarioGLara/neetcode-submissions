class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # if a value is more than once -> Return true
        # if every value is unique -> return false

        # Approach 1
        # Convert to set, then compare lengths
        # if the length remains the same -> False
        # otherwise, true
        # return len(nums) != len(set(nums))

        # Approach 2
        # Make a dictionary that counts the number of times a digit appears

        count = {}
        for i in nums:
            count[i] = count.get(i, 0) + 1
            if count[i] > 1:
                return True
        return False