class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        count = {}

        for i, num in enumerate(nums):
            partner = target - num
            if partner in count:
                return [count[partner], i]

            count[num] = i
        

                