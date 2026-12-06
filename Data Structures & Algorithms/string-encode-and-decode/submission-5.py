class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ""
        delimiter = output = ""
        for ch in "delimiterhere":
            delimiter = delimiter + chr(ord(ch) + 256)
        for word in strs:
            for ch in word:
                output = output + chr(ord(ch) + 256)
            output = output + delimiter
        return output


        

    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []
        word = ""
        for ch in s:
            word = word + chr(ord(ch)  - 256)

        output_list = [word for word in word.split("delimiterhere")]
        output_list.pop()
        return output_list
