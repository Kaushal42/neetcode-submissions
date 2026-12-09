class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       prevMap = {}

       for i,n in enumerate(nums):
        j = prevMap.get(target - nums[i])

        if j is not None:
            return [j,i]
        prevMap[n] = i