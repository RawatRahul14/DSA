class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:

        if len(nums) == 0:
            return []

        def str_helper(start, end):
            if start == end - 1:
                result.append(f"{nums[end-1]}")
            else:
                result.append(f"{nums[start]}->{nums[end-1]}")

        result = []
        start = 0
        end = 1

        while end < len(nums):
            if nums[end] - nums[end-1] == 1:
                pass

            else:
                str_helper(start, end)

                start = end

            end += 1

        str_helper(start, end)
        return result