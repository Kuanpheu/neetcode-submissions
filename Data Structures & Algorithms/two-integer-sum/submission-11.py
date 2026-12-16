class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numbers_dict = dict()
        for index, number in enumerate(nums):
            numbers_dict[number] = index
        for index, number in enumerate(nums):
            diff = target - number
            if diff in numbers_dict and numbers_dict[diff] != index:
                return [index, numbers_dict[diff]]
        return []