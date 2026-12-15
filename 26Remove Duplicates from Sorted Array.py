class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0

        start = 1  # index of the last unique element placed so far

        for i in range(2, len(nums)):
            if nums[i] != nums[start-1]:
                start += 1
                nums[start] = nums[i]  # overwrite next slot with new unique value

        return start + 1