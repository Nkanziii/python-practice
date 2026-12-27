class Solution:
    def firstUniqChar(self, s: str) -> int:
        counter = {}
    
        for char in s:
            if char in counter:
                counter[char] += 1
            else:
                counter[char] = 1
        
        for i, ch in enumerate(s):
            if counter[ch] == 1:
                return i
            
        return -1
            

        
        