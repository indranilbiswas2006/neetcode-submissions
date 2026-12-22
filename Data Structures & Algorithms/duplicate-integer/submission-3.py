class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap = {}

        for num in nums: 
            hashmap[num] = num


        return  not (len(hashmap) == len(nums))
    

        
