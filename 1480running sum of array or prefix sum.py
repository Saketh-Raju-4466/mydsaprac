class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = []
        ans.append(nums[0])
        for i in range (1,n):
            x = ans[i-1] + nums[i] #use only [] brackets as it is mentioned in question as array or list 
            ans.append(x)
        return ans 