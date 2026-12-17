class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [1] * len(nums)
        prefix = 1
        suffix = 1
        for i in range(len(nums)):
            result[i] = result[i] * prefix
            prefix = prefix * nums[i]

            j = len(nums) - i - 1
            result[j] = result[j] * suffix
            suffix = suffix * nums[j]
        return result