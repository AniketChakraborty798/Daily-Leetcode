class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)
        L = [1] * n
        R = [1] * n

        for i in range(1, n):
            L[i] = 2
            if i >= 2 and nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1

        for i in range(n - 2, -1, -1):
            R[i] = 2
            if i + 2 < n and nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1

        ans = max(L)
        for i in range(n):
            if i > 0:
                ans = max(ans, L[i-1] + 1)
            if i < n - 1:
                ans = max(ans, R[i+1] + 1)
            if 0 < i < n - 1:
                diff = nums[i+1] - nums[i-1]
                if diff % 2 == 0:
                    d = diff // 2
                    left = L[i-1] if i >= 2 and nums[i-1] - nums[i-2] == d else 1
                    right = R[i+1] if i + 2 < n and nums[i+2] - nums[i+1] == d else 1
                    ans = max(ans, left + 1 + right)
        return ans