class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split(" ")
        # shortcut to False if the number of words in s != len(pattern)?
        if len(words) != len(pattern):
            return False
        char_word = {}
        store = set()

        for i, (c, w) in enumerate(zip(pattern, words)):
            if c in char_word:
                if words[char_word[c]] != w:
                    return False
            else:
                if (
                    w in store
                ):  # because strictly 1 <=> 1 relationship between labels and words
                    return False
                char_word[c] = i
                store.add(w)
        return True
