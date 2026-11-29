class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 0:
            return True
        if len(s) == 1:
            return False

        validator = []
        pairs = {')':'(', '}':'{',']':'['}

        for ch in s:
            if ch not in ['(', '{', '[',')','}',']']:
                continue
            if ch in ['(', '{', '[']:
                validator.append(ch)
                continue
            if ch in [')','}',']'] and len(validator) == 0:
                return False
            if pairs.get(ch, None) != validator[-1] or len(validator) == 0:
                    return False
            else:
                validator.pop()

        if len(validator) != 0:
            return False

        return True