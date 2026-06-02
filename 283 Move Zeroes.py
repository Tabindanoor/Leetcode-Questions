class Solution(object):
    def moveZeroes(self, nums):
        # Two-pointer approach
        right =0
        for i in range(len(nums)):
            if nums[i] !=0:
                nums[i],nums[right] = nums[right],nums[i]
                right+=1
            
                