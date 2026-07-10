class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i = 0
        while (i < len(nums)):
            # create variable where it is the remainder of the target 
            rem = (target - nums[i])
            if (rem in nums[i+1:]):
                return ([i,nums.index(rem,i+1)])
            
            i += 1        