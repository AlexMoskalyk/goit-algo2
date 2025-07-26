import mmh3


class BloomFilter:
    def __init__(self, size: int, num_hashes: int):
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [False] * size

    def _hashes(self, item: str):
        for i in range(self.num_hashes):
            yield mmh3.hash(item, seed=i) % self.size

    def add(self, item: str):
        if not isinstance(item, str) or not item:
            return
        for hash_val in self._hashes(item):
            self.bit_array[hash_val] = True

    def __contains__(self, item: str) -> bool:
        if not isinstance(item, str) or not item:
            return False
        return all(self.bit_array[hash_val] for hash_val in self._hashes(item))


def check_password_uniqueness(
    bloom_filter: BloomFilter, new_passwords: list[str]
) -> dict[str, str]:
    result = {}
    for password in new_passwords:
        if not isinstance(password, str) or not password:
            result[str(password)] = "некоректний пароль"
        elif password in bloom_filter:
            result[password] = "вже використаний"
        else:
            result[password] = "унікальний"
            bloom_filter.add(password)
    return result


if __name__ == "__main__":
    # Ініціалізація фільтра Блума
    bloom = BloomFilter(size=1000, num_hashes=5)

    # Додавання існуючих паролів
    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)

    # Перевірка нових паролів
    new_passwords_to_check = [
        "password123",
        "newpassword",
        "admin123",
        "guest",
        "",
        None,
    ]
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    # Виведення результатів
    for password, status in results.items():
        print(f"Пароль '{password}' — {status}.")
