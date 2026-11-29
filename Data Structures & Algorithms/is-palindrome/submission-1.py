class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.strip()
        s = s.lower()
        i = 0
        j = len(s) - 1

        while i <= j:
            if not (s[i].isalpha() or s[i].isnumeric()):
                i += 1
                continue
            if not (s[j].isalpha() or s[j].isnumeric()):
                j -= 1
                continue
            if s[i] != s[j]:
                return False
            else:
                i += 1
                j -= 1
        return True

        