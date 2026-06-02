class Solution(object):
    def sortedSquares(self, nums):

        # ist method (more space complexity, time complexity will be same in both solutions)
        # arr=[]
        # for i in nums:
        #     arr.append(i*i)
        # return sorted(arr)


        # 2nd method ( less space complexity)
        for i in range(len(nums)):
            nums[i]=  nums[i]*nums[i]
        return sorted(nums)

        