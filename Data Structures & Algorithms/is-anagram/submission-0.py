class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sft = {} 
        tft = {}

        for char in s: 
            if not (char in sft): 
                sft[char] = 0
            value = sft[char] + 1
            sft[char] = value

        for char in t: 
            if not (char in tft): 
                tft[char] = 0
            value = tft[char] + 1
            tft[char] = value
        
        print(tft)
        print(sft)
        
        return sft == tft
            
        