class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)

        for word in strs:
            count = [0] * 26

            for ch in word:
                count[ord(ch) - ord('a')] += 1
            signature = tuple(count)
            anagram_map[signature].append(word)

        return list(anagram_map.values())

                        



        

        