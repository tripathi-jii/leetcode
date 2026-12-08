class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        mini = float('inf')
        ans = 0

        for i in range(n):
            left += nums[i]
            right = total - left

            a = left // (i + 1)
            b = right // (n - i - 1) if i != n - 1 else 0

            diff = abs(a - b)

            if diff < mini:
                mini = diff
                ans = i

        return ans