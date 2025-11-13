import requests
import re
from collections import Counter

API_URL = "https://api.hh.ru/vacancies"

# примитивный список русских стоп-слов (можно расширить)
STOP_WORDS = {
    "и", "в", "во", "на", "но", "не", "для", "от", "до", "по", "с", "со", "к",
    "над", "под", "из", "или", "а", "о", "об", "обо", "что", "это", "как",
    "так", "же", "то", "же", "бы", "быть", "есть", "при", "из-за", "у",
    "мы", "вы", "они", "он", "она", "оно", "требуется", "обязанности",
    "умение", "знание", "работа", "опыт", "лет", "год", "должности"
}


def tokenize(text: str):
    text = text.lower()
    # оставляем только буквы/цифры и пробел
    text = re.sub(r"[^a-zа-я0-9]+", " ", text)
    tokens = [t for t in text.split() if t and t not in STOP_WORDS and len(t) > 2]
    return tokens


def get_ngrams(tokens, n=2):
    return [" ".join(tokens[i:i+n]) for i in range(len(tokens) - n + 1)]


def fetch_vacancies_for_ngrams(pages=2, per_page=50):
    """
    Можно использовать тот же industry=7 или любой другой фильтр.
    """
    all_items = []
    for page in range(pages):
        params = {
            "industry": 7,
            "per_page": per_page,
            "page": page
        }
        resp = requests.get(API_URL, params=params)
        data = resp.json()
        all_items.extend(data.get("items", []))
    return all_items


def task_c_ngrams(n=2, top_k=50):
    items = fetch_vacancies_for_ngrams(pages=2, per_page=50)

    all_tokens = []
    for item in items:
        snippet = item.get("snippet") or {}
        req = snippet.get("requirement") or ""
        resp = snippet.get("responsibility") or ""
        tokens = tokenize(req) + tokenize(resp)
        all_tokens.extend(tokens)

    ngrams_list = get_ngrams(all_tokens, n=n)
    counter = Counter(ngrams_list)

    print(f"Топ-{top_k} {n}-грамм (навыки/компетенции):")
    for phrase, freq in counter.most_common(top_k):
        print(f"{phrase}: {freq}")


if __name__ == "__main__":
    # биграммы навыков
    task_c_ngrams(n=2, top_k=50)
