class Solution:
    '''
    fixed sliding window
    logic: compare the elements of each window to the elements of s1 
    edge cases: 
    s1 ==> "" s2 ==> "abcde" return false
    s1 ==> " " s2 ==> "abcde " return true

    plan:
    1. find length of s1  (window size)
    1a. turn s1 into a list
    2. left pointer starts at zero, right pointer starts at len of s1
    3. if list elements in window return true, else keep going  
    
    '''
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)> len(s2):
            return False
        s1count = [0] *26
        s2count = [0] *26
        
        for i in range(len(s1)):
            s1count[ord(s1[i]) - ord('a')] +=1 
            s2count[ord(s2[i]) - ord('a')] +=1 
        
        l = 0

        for i in range(len(s1), len(s2)):
            if s1count == s2count:
                return True
            s2count[ord(s2[l])-ord('a')] -=1
            s2count[ord(s2[i])-ord('a')] +=1
            
            l +=1
        return s1count == s2count



    #     freq_map = {}
    #     freq_map_dos = {}
    #     r = len(s1)
    #     s2_len = len(s2)
    #     if r > s2_len:
    #         return False
    #     for i in range(r):
    #         freq_map[s1[i]] = freq_map.get(s1[i], 0) + 1
    #     for j in range(s2_len):
    #         while r>j and j<s2_len:
    #             freq_map_dos[s2[j]] = freq_map_dos.get(s2[j],0) +1
    #             j +=1
    #         if freq_map_dos == freq_map:
    #             return True
    #         else:
    #             freq_map_dos = {}
    #             r +=1 
    #     return False

        # window_size = len(s1)
        # s1= list(s1)
        # window = list(s2[:window_size])
        # for l in range (window_size, len(s2)):
        #     if window in s1:
        #         return True
        #     window = s2[i:]


        
        