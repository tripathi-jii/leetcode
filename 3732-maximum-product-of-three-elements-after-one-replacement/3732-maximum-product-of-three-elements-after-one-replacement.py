class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        m = 10**5

        a = sorted(nums, key=abs, reverse=True)
        ans = m * abs(a[0]) * abs(a[1])

        if n >= 4:
            ans = max(ans, nums[-1] * nums[-2] * nums[-3])
            ans = max(ans, nums[0] * nums[1] * nums[-1])

        return ans