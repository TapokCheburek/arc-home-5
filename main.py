from collections import Counter
import requests

def get_text(url):
    response = requests.get(url)
    return response.text


def main():
    words_file = "words.txt"
    url = "https://eng.mipt.ru/why-mipt/"
    try:
        text = get_text(url)
    except Exception as e:
        print(f"Ошибка загрузки текста: {e}")
        raise

    with open(words_file, 'r') as file:
        words_list = {line.strip().lower() for line in file if line.strip()}

    word_counts = Counter(text.lower().split())
    frequencies = {word: word_counts.get(word, 0) for word in words_list}

    print(frequencies)

if __name__ == "__main__":
    main()