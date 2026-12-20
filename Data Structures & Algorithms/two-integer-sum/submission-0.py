class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}
        output = []

        for i in range(len(nums)):
            t2 = target - nums[i]

            if t2 in hm:
                output.append(hm[t2])
                output.append(i)
                return output
            else:
                hm[nums[i]]=i

