class Solution:
    def findMin(self, nums: List[int]) -> int:
        start, end = 0, len(nums) - 1

        while start < end:
            mid = (start + end) // 2

            if nums[mid] > nums[end]:
                # The minimum is to the right of mid.
                start = mid + 1
            else:
                # The minimum is at mid or to its left.
                end = mid

        return nums[start]
