class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, word: str, value):
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_end = True
        node.value = value

    def get(self, word: str):
        node = self.root
        for char in word:
            if char not in node.children:
                return None
            node = node.children[char]
        return node.value if node.is_end else None
    


class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        if not isinstance(pattern, str):
            raise ValueError("Патерн має бути рядком (str)")

        # DFS-прохід по всьому Trie для збору слів
        result = 0
        def dfs(node, path):
            nonlocal result
            if node.is_end and path.endswith(pattern):
                result += 1
            for char, child in node.children.items():
                dfs(child, path + char)
        dfs(self.root, "")
        return result

    def has_prefix(self, prefix) -> bool:
        if not isinstance(prefix, str):
            raise ValueError("Префікс має бути рядком (str)")

        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True  # принаймні один вузол із таким префіксом знайдено


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка суфіксів
    assert trie.count_words_with_suffix("e") == 1      # apple
    assert trie.count_words_with_suffix("ion") == 1    # application
    assert trie.count_words_with_suffix("a") == 1      # banana
    assert trie.count_words_with_suffix("at") == 1     # cat

    # Перевірка префіксів
    assert trie.has_prefix("app") == True     # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True     # banana
    assert trie.has_prefix("ca") == True      # cat

    print("✅ Усі тести пройдено успішно!")