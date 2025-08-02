import timeit
from functools import lru_cache
import matplotlib.pyplot as plt


@lru_cache(maxsize=None)
def fibonacci_lru(n):
    if n <= 1:
        return n
    return fibonacci_lru(n - 1) + fibonacci_lru(n - 2)


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = self.right = None


class SplayTree:
    def __init__(self):
        self.root = None

    def _rotate_right(self, x):
        y = x.left
        x.left = y.right
        y.right = x
        return y

    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        return y

    def _splay(self, root, key):
        if root is None or root.key == key:
            return root

        if key < root.key:
            if root.left is None:
                return root
            if key < root.left.key:
                root.left.left = self._splay(root.left.left, key)
                root = self._rotate_right(root)
            elif key > root.left.key:
                root.left.right = self._splay(root.left.right, key)
                if root.left.right:
                    root.left = self._rotate_left(root.left)
            return self._rotate_right(root) if root.left else root
        else:
            if root.right is None:
                return root
            if key > root.right.key:
                root.right.right = self._splay(root.right.right, key)
                root = self._rotate_left(root)
            elif key < root.right.key:
                root.right.left = self._splay(root.right.left, key)
                if root.right.left:
                    root.right = self._rotate_right(root.right)
            return self._rotate_left(root) if root.right else root

    def insert(self, key, value):
        if not self.root:
            self.root = Node(key, value)
            return

        self.root = self._splay(self.root, key)

        if self.root.key == key:
            self.root.value = value
            return

        new_node = Node(key, value)
        if key < self.root.key:
            new_node.right = self.root
            new_node.left = self.root.left
            self.root.left = None
        else:
            new_node.left = self.root
            new_node.right = self.root.right
            self.root.right = None
        self.root = new_node

    def get(self, key):
        self.root = self._splay(self.root, key)
        if self.root and self.root.key == key:
            return self.root.value
        return None


def fibonacci_splay(n, tree):
    cached = tree.get(n)
    if cached is not None:
        return cached
    if n <= 1:
        tree.insert(n, n)
        return n
    val = fibonacci_splay(n - 1, tree) + fibonacci_splay(n - 2, tree)
    tree.insert(n, val)
    return val


# --- Збір даних ---
results = []
n_values = list(range(0, 1000, 50))

for n in n_values:
    lru_time = timeit.timeit(lambda: fibonacci_lru(n), number=1)
    tree = SplayTree()
    splay_time = timeit.timeit(lambda: fibonacci_splay(n, tree), number=1)
    results.append((n, lru_time, splay_time))

# --- Виведення таблиці ---
print(f"{'n':<10}{'LRU Cache Time (s)':<25}{'Splay Tree Time (s)'}")
print("-" * 55)
for row in results:
    print(f"{row[0]:<10}{row[1]:<25.10f}{row[2]:.10f}")

# --- Очікування перед побудовою графіка ---
input("\nНатисни Enter, щоб побудувати графік...")

# --- Побудова графіка ---
n_vals = [row[0] for row in results]
lru_times = [row[1] for row in results]
splay_times = [row[2] for row in results]

plt.plot(n_vals, lru_times, label="LRU Cache", marker="o")
plt.plot(n_vals, splay_times, label="Splay Tree", marker="s")
plt.xlabel("n")
plt.ylabel("Середній час виконання (сек)")
plt.title("Порівняння часу обчислення чисел Фібоначчі")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
