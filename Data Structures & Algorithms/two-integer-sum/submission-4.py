class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexes = {}
        for i in range(0, len(nums)):
            diff = target-nums[i]
            if diff in indexes:
                return [indexes[diff], i]
            indexes[nums[i]] = i
