class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        results = []
        sums = 0

        for n in nums:
            sums += n
            results.append(sums)
        
        return results