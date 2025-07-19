import csv
import random
from timeit import timeit
from BTrees.OOBTree import OOBTree

# === ФУНКЦІЇ ДОДАВАННЯ ===

def add_item_to_tree(tree, item):
    tree[item["ID"]] = item

def add_item_to_dict(d, item):
    d[item["ID"]] = item

# === ФУНКЦІЇ ДІАПАЗОННОГО ЗАПИТУ ===

def range_query_tree(tree, min_price, max_price):
    return [v for k, v in tree.items() if min_price <= v["Price"] <= max_price]

def range_query_dict(d, min_price, max_price):
    return [v for v in d.values() if min_price <= v["Price"] <= max_price]

# === ЗАВАНТАЖЕННЯ CSV ===

def load_data_from_csv(filepath):
    items = []
    with open(filepath, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            item = {
                "ID": int(row["ID"]),
                "Name": row["Name"],
                "Category": row["Category"],
                "Price": float(row["Price"])
            }
            items.append(item)
    return items

# === ОСНОВНА ЧАСТИНА ===

def main():
    filepath = "generated_items_data.csv"
    items = load_data_from_csv(filepath)

    tree = OOBTree()
    d = {}

    for item in items:
        add_item_to_tree(tree, item)
        add_item_to_dict(d, item)

    # Випадковий діапазон для запиту
    min_price = 20
    max_price = 200

    # Вимірювання часу виконання 100 діапазонних запитів
    tree_time = timeit(lambda: range_query_tree(tree, min_price, max_price), number=100)
    dict_time = timeit(lambda: range_query_dict(d, min_price, max_price), number=100)

    # Вивід результатів
    print(f"Total range_query time for OOBTree: {tree_time:.6f} seconds")
    print(f"Total range_query time for Dict: {dict_time:.6f} seconds")

if __name__ == "__main__":
    main()