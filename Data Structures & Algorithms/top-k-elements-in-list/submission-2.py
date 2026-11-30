class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if k == 0:
            return []
        if k == len(nums):
            return nums

        dict = Counter(nums)
        return_list = []
        for x in dict.most_common(k):
            a, _ = x
            return_list.append(a)
        
    
        return return_list

            