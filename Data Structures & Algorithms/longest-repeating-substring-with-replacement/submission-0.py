class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq_map = {}
        l = 0
        res = 0
        for r in range(len(s)):
            freq_map[s[r]] = freq_map.get(s[r], 0) + 1
            max_num = max(freq_map.values())
            while (r-l+1) - max_num > k:
                freq_map[s[l]] -=1 
                l +=1
                max_num = max(freq_map.values())
            res = max(r-l+1, res)
        return res




        # freq_map = {}
        # count =0
        # for i in s:
        #     freq_map[i] = freq_map.get(i,0) + 1
        # while count<k:
        #     for i in range(len(s)):
        #         if s[i] != ?:
        #             s[i] = ? 
                
                    
        

        
        