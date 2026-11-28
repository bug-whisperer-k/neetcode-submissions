import math
from typing import List

def get_word_length(word: str) -> int:
    return len(word)

def get_absolute_value(number: int) -> int:
    return abs(number)

def sort_words(words: List[str]) -> List[str]:
    return sorted(words, key=get_word_length, reverse=True)


def sort_numbers(numbers: List[int]) -> List[int]:
    return sorted(numbers, key=get_absolute_value)


# do not modify below this line
print(sort_words(["cherry", "apple", "blueberry", "banana", "watermelon", "zucchini", "kiwi", "pear"]))

print(sort_numbers([1, -5, -3, 2, 4, 11, -19, 9, -2, 5, -6, 7, -4, 2, 6]))
