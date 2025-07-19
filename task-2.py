class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str):
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_end = True


class LongestCommonWord(Trie):
    def find_longest_common_word(self, strings) -> str:
        if not isinstance(strings, list) or not all(isinstance(s, str) for s in strings):
            raise ValueError("Очікується список рядків")

        if not strings:
            return ""

        # Вставляємо всі слова в Trie
        for word in strings:
            self.insert(word)

        # Шукаємо спільний префікс
        prefix = ""
        node = self.root
        while True:
            # умова продовження: тільки один варіант і вузол не кінець слова
            if len(node.children) == 1 and not node.is_end:
                char = next(iter(node.children))
                prefix += char
                node = node.children[char]
            else:
                break
        return prefix

# ==============================

if __name__ == "__main__":
    trie = LongestCommonWord()
    strings = ["flower", "flow", "flight"]
    assert trie.find_longest_common_word(strings) == "fl"

    trie = LongestCommonWord()
    strings = ["interspecies", "interstellar", "interstate"]
    assert trie.find_longest_common_word(strings) == "inters"

    trie = LongestCommonWord()
    strings = ["dog", "racecar", "car"]
    assert trie.find_longest_common_word(strings) == ""

    trie = LongestCommonWord()
    strings = []
    assert trie.find_longest_common_word(strings) == ""

    trie = LongestCommonWord()
    strings = ["apple"]
    assert trie.find_longest_common_word(strings) == "apple"

    print("✅ Усі тести пройдено успішно!")