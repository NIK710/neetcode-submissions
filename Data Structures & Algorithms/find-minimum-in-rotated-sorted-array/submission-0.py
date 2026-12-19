class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        if(n==1):
            return nums[0]

        start = 0
        end = n

        for i in range (n):
            half = int((end-start)/2)

            fh_start = nums[start]
            fh_end = nums[half]
            sh_start = nums[half+1]
            sh_end = nums[end-1]

            if(fh_end>sh_start):
                return sh_start
            elif (fh_start>sh_end):
                end = int((end-start)/2) + start
            else: 
                start = int((end-start)/2) + start
