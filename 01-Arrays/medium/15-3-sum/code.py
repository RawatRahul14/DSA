class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()

        result = []

        for i in range(len(nums)-2):

            if i > 0 and nums[i] == nums[i-1]:
                continue

            start = i + 1
            end = len(nums) - 1
            seen = []

            while start < end:
                summ = nums[start] + nums[end] + nums[i]

                if summ == 0:
                    result.append([nums[i], nums[start], nums[end]])

                    start += 1
                    end -= 1

                    while start < end and nums[start] == nums[start - 1]:
                        start += 1

                    while start < end and nums[end] == nums[end + 1]:
                        end -= 1

                elif summ > 0:
                    end -= 1
                else:
                    start += 1

        return result