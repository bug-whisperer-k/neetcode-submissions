class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums

        returnlist = []
        product = 1
        
        zeroindices = []
        for i in range(0, len(nums)):
            if nums[i] == 0:
                zeroindices.append(i)
                pass
            else:
                product = product * nums[i]     
            i += 1

        if len(zeroindices) == len(nums):
            # All are zeroes
            returnlist = [0] * len(nums)
            return returnlist
        elif len(zeroindices) == 0:
            returnlist = [product // x for x in nums]
            return returnlist
        else:
            # we seem to have some zeroes not sure where they are
            for i in range(0, len(nums)):
                if nums[i] == 0 and len(zeroindices) == 1:
                    returnlist.append(product)
                    pass
                if nums[i] == 0 and len(zeroindices) > 1:
                    returnlist.append(0)
                    pass
                if nums[i] != 0 and len(zeroindices) >= 1:
                    returnlist.append(0)
                    pass
                if nums[i] != 0 and len(zeroindices) == 0:
                    returnlist.append(product//nums[i])

                i += 1

        return returnlist

            