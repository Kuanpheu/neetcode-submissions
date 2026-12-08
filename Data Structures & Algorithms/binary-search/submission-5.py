class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1
        while low <= high or mid > len(nums) or mid < 0:
            mid = abs(low + (high - low) // 2)
            if nums[mid] < target:
                low = mid + 1
            if nums[mid] > target:
                high = mid - 1
            if nums[mid] == target:
                return mid
        return -1