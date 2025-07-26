import time
import re
import math
import mmh3


class HyperLogLog:
    def __init__(self, p=14):
        self.p = p
        self.m = 1 << p
        self.registers = [0] * self.m
        self.alpha = self._get_alpha()
        self.small_range_correction = 5 * self.m / 2

    def _get_alpha(self):
        if self.p <= 16:
            return 0.673
        elif self.p == 32:
            return 0.697
        else:
            return 0.7213 / (1 + 1.079 / self.m)

    def add(self, item):
        x = mmh3.hash(str(item), signed=False)
        j = x & (self.m - 1)
        w = x >> self.p
        self.registers[j] = max(self.registers[j], self._rho(w))

    def _rho(self, w):
        return len(bin(w)) - 2 if w > 0 else 32

    def count(self):
        Z = sum(2.0**-r for r in self.registers)
        E = self.alpha * self.m * self.m / Z
        if E <= self.small_range_correction:
            V = self.registers.count(0)
            if V > 0:
                return self.m * math.log(self.m / V)
        return E


def load_ips_from_log(filepath: str) -> list[str]:
    ip_pattern = re.compile(r"^\d{1,3}(?:\.\d{1,3}){3}")
    ips = []
    with open(filepath, "r") as f:
        for line in f:
            match = ip_pattern.match(line)
            if match:
                ips.append(match.group())
    return ips


def count_unique_exact(ips: list[str]) -> tuple[int, float]:
    start = time.time()
    unique_count = len(set(ips))
    duration = time.time() - start
    return unique_count, duration


def count_unique_hll(ips: list[str], p=14) -> tuple[int, float]:
    hll = HyperLogLog(p)
    start = time.time()
    for ip in ips:
        hll.add(ip)
    estimate = hll.count()
    duration = time.time() - start
    return int(estimate), duration


if __name__ == "__main__":
    # Завантаження логів
    filename = "lms-stage-access.log"
    ips = load_ips_from_log(filename)

    # Підрахунок
    exact_count, exact_time = count_unique_exact(ips)
    hll_count, hll_time = count_unique_hll(ips)

    # Виведення результатів
    print("\nРезультати порівняння:")
    print(f"{'Метод':<25}{'Унікальні елементи':<25}{'Час виконання (сек.)'}")
    print(f"{'Точний підрахунок':<25}{exact_count:<25}{round(exact_time, 4)}")
    print(f"{'HyperLogLog':<25}{hll_count:<25}{round(hll_time, 4)}")
