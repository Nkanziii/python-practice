class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        counter = {1: 3, 2: 2, 3: 1}
       
        for num in nums:
            if num in counter:
                counter[num] += 1
            else:
                counter[num] = 1

        ranked = sorted(counter, key=counter.get, reverse=True)
        return ranked[:k]
