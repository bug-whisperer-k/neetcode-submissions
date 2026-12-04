def quicksort(nums: list[int]) -> list[int]:
    if len(nums) <= 1:
        return nums

    pivot = len(nums) // 2

    left = [x for x in nums if x < nums[pivot]]
    mid = [x for x in nums if x == nums[pivot]]
    right = [x for x in nums if x > nums[pivot]]

    return quicksort(left) + mid + quicksort(right)

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = quicksort(nums)
        returnList = []
        for i in range(len(nums)):
            j = i + 1
            k = len(nums) - 1
            while j < k:
                target = 0 - nums[i]
                if nums[j] + nums[k] == target:
                    if [nums[i], nums[j], nums[k]] not in returnList:
                        returnList.append([nums[i], nums[j], nums[k]])
                    k -= 1
                if nums[j] + nums[k] > target:
                    k -= 1
                if nums[j] + nums[k] < target:
                    j += 1
        return returnList