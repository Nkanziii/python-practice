class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        counter = {}

        for num in nums:
            if num in counter:
                counter[num] += 1
            else:
                counter[num] = 1
            

        for x, y in counter.items():
            if y >= 2:
                return True
        
        return False
        