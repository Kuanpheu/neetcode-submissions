class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for low_num in range(len(nums)):
            for high_num in range(len(nums)):
                if nums[high_num] + nums[low_num] == target and high_num != low_num:
                    return [low_num, high_num]
        return []