class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        nums = sorted(nums)
        for i, n in enumerate(nums):
            if n > 0:
                break

            if i > 0 and n== nums[i - 1]:
                continue
            target = -n
            j,k = i+1, len(nums) - 1
            while j < k:
                res = nums[j] + nums[k]
                if res < target:
                    j += 1
                elif res > target:
                    k-=1
                else:
                    triplets.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j-1]:
                        j += 1
            
        
        return triplets