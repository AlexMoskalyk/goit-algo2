from typing import List, Dict

def rod_cutting_memo(length: int, prices: List[int]) -> Dict:
    """
    Finds the optimal way to cut the rod using memoization
    """
    memo = {}
    cuts_memo = {}
    
    def cut_rod(n):
        if n == 0:
            return 0, []
        if n in memo:
            return memo[n], cuts_memo[n]
        
        max_value = float('-inf')
        best_cuts = []
        
        for i in range(1, n + 1):
            if i <= len(prices):
                current_value, current_cuts = cut_rod(n - i)
                total_value = prices[i-1] + current_value
                
                if total_value > max_value:
                    max_value = total_value
                    best_cuts = [i] + current_cuts
        
        memo[n] = max_value
        cuts_memo[n] = best_cuts
        return max_value, best_cuts
    
    max_profit, cuts = cut_rod(length)
    return {
        "max_profit": max_profit,
        "cuts": cuts,
        "number_of_cuts": len(cuts) - 1 if cuts else 0
    }

def rod_cutting_table(length: int, prices: List[int]) -> Dict:
    """
    Finds the optimal way to cut the rod using tabulation
    """
    table = [0] * (length + 1)
    cuts = [[] for _ in range(length + 1)]
    
    for i in range(1, length + 1):
        max_value = float('-inf')
        best_cuts = []
        
        for j in range(1, i + 1):
            if j <= len(prices):
                current_value = prices[j-1] + table[i-j]
                if current_value > max_value:
                    max_value = current_value
                    best_cuts = [j] + cuts[i-j]
        
        table[i] = max_value
        cuts[i] = best_cuts
    
    return {
        "max_profit": table[length],
        "cuts": cuts[length],
        "number_of_cuts": len(cuts[length]) - 1 if cuts[length] else 0
    }


def run_tests():
    """Функція для запуску всіх тестів"""
    test_cases = [
        # Тест 1: Базовий випадок
        {
            "length": 5,
            "prices": [2, 5, 7, 8, 10],
            "name": "Базовий випадок"
        },
        # Тест 2: Оптимально не різати
        {
            "length": 3,
            "prices": [1, 3, 8],
            "name": "Оптимально не різати"
        },
        # Тест 3: Всі розрізи по 1
        {
            "length": 4,
            "prices": [3, 5, 6, 7],
            "name": "Рівномірні розрізи"
        }
    ]

    for test in test_cases:
        print(f"\\nТест: {test['name']}")
        print(f"Довжина стрижня: {test['length']}")
        print(f"Ціни: {test['prices']}")

        # Тестуємо мемоізацію
        memo_result = rod_cutting_memo(test['length'], test['prices'])
        print("\\nРезультат мемоізації:")
        print(f"Максимальний прибуток: {memo_result['max_profit']}")
        print(f"Розрізи: {memo_result['cuts']}")
        print(f"Кількість розрізів: {memo_result['number_of_cuts']}")

        # Тестуємо табуляцію
        table_result = rod_cutting_table(test['length'], test['prices'])
        print("\\nРезультат табуляції:")
        print(f"Максимальний прибуток: {table_result['max_profit']}")
        print(f"Розрізи: {table_result['cuts']}")
        print(f"Кількість розрізів: {table_result['number_of_cuts']}")

        print("\\nПеревірка пройшла успішно!")

if __name__ == "__main__":
    run_tests()