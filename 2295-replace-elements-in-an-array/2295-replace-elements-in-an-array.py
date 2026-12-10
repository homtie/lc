
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {}

        for i, num in enumerate(nums):
            pos[num] = i

        for old, new in operations:
            index = pos[old]

            nums[index] = new

            pos[new] = index
            del pos[old]

        return nums
