class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = dict()
        for index, number in enumerate(nums):
            nums_dict[number] = index
        for index, number in enumerate(nums):
            diff = target - number
            if diff in nums_dict and nums_dict[diff] != index:
                return [index, nums_dict[diff]]
        return []
