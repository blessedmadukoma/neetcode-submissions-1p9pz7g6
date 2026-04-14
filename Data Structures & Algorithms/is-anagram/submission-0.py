class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # first check if the lengths are the same
        if len(s) != len(t):
            return False

        # use hash tables (maps) to store letter as key and occurence as value for both 
        s_map = {}
        for letter in s:
            if letter in s_map.keys():
                s_map[letter] += 1
            else:
                s_map[letter] = 1

        t_map = {}
        for letter in t:
            if letter in t_map.keys():
                t_map[letter] += 1
            else:
                t_map[letter] = 1

        if s_map == t_map:
            return True
        return False
        
        