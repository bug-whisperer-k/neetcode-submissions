class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        # Convert both strings to dicts

        dict1 = {}
        dict2 = {}
        for ch in s:
            if not dict1.get(ch, None):
                dict1[ch] = 1
            else:
                dict1[ch] += 1
        for ch in t:
            if not dict2.get(ch, None):
                dict2[ch] = 1
            else:
                dict2[ch] += 1
        
        if dict1 == dict2:
            return True
        
        return False
