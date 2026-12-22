class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:

        biggest = 0

        for i in accounts:
            total = 0
            for money in i:
                total += money
            if total > biggest:
                biggest = total
        
        return biggest

