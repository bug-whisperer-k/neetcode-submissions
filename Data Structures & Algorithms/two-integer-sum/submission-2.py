class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        if len(nums) <= 1:
            return nums

        # Enumerate the list to a dict
        indices = {index: value for value, index in enumerate(nums)}

        for i,n in enumerate(nums):
            diff = target - n
            if diff in indices and indices[diff] != i:
                return [i, indices[diff]]
        