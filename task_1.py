import requests
import re
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup
from collections import defaultdict, Counter
from multiprocessing import Pool, cpu_count


# Завантаження та очищення тексту зі сторінки Вікіпедії
def download_clean_text(url: str) -> str:
    response = requests.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    content = soup.find("div", {"id": "bodyContent"})
    paragraphs = content.find_all("p")
    text = " ".join(p.get_text() for p in paragraphs)
    return text


# Map-функція
def map_function(text_chunk: str) -> dict[str, int]:
    words = re.findall(r"\b\w+\b", text_chunk.lower())
    local_counter = defaultdict(int)
    for word in words:
        local_counter[word] += 1
    return local_counter


# Reduce-функція
def reduce_function(mapped_results: list[dict[str, int]]) -> dict[str, int]:
    final_counter = defaultdict(int)
    for part in mapped_results:
        for word, count in part.items():
            final_counter[word] += count
    return final_counter


# Візуалізація
def visualize_top_words(word_freq: dict[str, int], top_n: int = 10):
    most_common = Counter(word_freq).most_common(top_n)
    words, counts = zip(*most_common)

    plt.figure(figsize=(10, 6))
    plt.bar(words, counts)
    plt.title(f"Топ {top_n} найчастіше вживаних слів")
    plt.xlabel("Слова")
    plt.ylabel("Частота")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


# Головна функція
def main():
    url = (
        "https://uk.wikipedia.org/wiki/Пайтон"  # Приклад: сторінка "Пайтон" українською
    )
    print("Завантаження сторінки Вікіпедії...")
    text = download_clean_text(url)

    # Поділ на частини
    num_chunks = cpu_count()
    chunk_size = len(text) // num_chunks
    chunks = [text[i * chunk_size : (i + 1) * chunk_size] for i in range(num_chunks)]

    print("Виконання MapReduce...")
    with Pool(processes=num_chunks) as pool:
        mapped = pool.map(map_function, chunks)

    reduced = reduce_function(mapped)

    print("Візуалізація результатів...")
    visualize_top_words(reduced, top_n=10)


if __name__ == "__main__":
    main()
