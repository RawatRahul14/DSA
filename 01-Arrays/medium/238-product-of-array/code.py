class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        l_mul = 1
        r_mul = 1
        left = []
        right = [1] * len(nums)
        for i in range(len(nums)):
            left.append(l_mul)
            right[len(nums)-i-1] = r_mul

            l_mul *= nums[i]
            r_mul *= nums[-i-1]

        return [left[i] * right[i] for i in range(len(nums))]