class Solution(object):
    def getSumAbsoluteDifferences(self, nums):
        n = len(nums)
        result = [0] * n

        total_sum = sum(nums)
        left_sum = 0

        for i in range(n):
            right_sum = total_sum - left_sum - nums[i]
            result[i] = (nums[i] * i - left_sum) + (right_sum - nums[i] * (n - i - 1))
            left_sum += nums[i]

        return result
