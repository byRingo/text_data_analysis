import requests
from time import sleep

API_URL = "https://api.hh.ru/vacancies"

# из задания a)
CURRENCY_TO_RUB = {
    "RUR": 1.0,
    "RUB": 1.0,
    "USD": 90.0,
    "KZT": 0.20,
    "UZS": 0.0065,
    "KGS": 0.90,
}


def extract_salary_to_rub(salary_obj):
    if not salary_obj:
        return None

    cur = salary_obj.get("currency")
    if not cur or cur not in CURRENCY_TO_RUB:
        return None

    s_from = salary_obj.get("from")
    s_to = salary_obj.get("to")

    if s_from is not None and s_to is not None:
        base = (s_from + s_to) / 2.0
    elif s_from is not None:
        base = float(s_from)
    elif s_to is not None:
        base = float(s_to)
    else:
        return None

    return base * CURRENCY_TO_RUB[cur]


# id городов на HH
CITIES = {
    "Пермь": 72,
    "Екатеринбург": 3,
    "Санкт-Петербург": 2,
    "Москва": 1,
    "Россия": 113,  # вся РФ
}


def fetch_python_vacancies(area_id, pages=1, per_page=50):
    """
    Забираем несколько страниц вакансий Python-разработчиков по региону.
    """
    all_items = []
    for page in range(pages):
        params = {
            "text": "python разработчик",  # можно просто "python"
            "area": area_id,
            "per_page": per_page,
            "page": page,
        }
        resp = requests.get(API_URL, params=params)
        data = resp.json()
        all_items.extend(data.get("items", []))
        # небольшая пауза, чтобы HH не забанил
        sleep(0.3)
    return all_items


def calc_avg_salary_from_items(items):
    salaries = []
    for item in items:
        rub_salary = extract_salary_to_rub(item.get("salary"))
        if rub_salary is not None:
            salaries.append(rub_salary)
    if not salaries:
        return None
    return sum(salaries) / len(salaries)


def task_b_compare_cities():
    results = {}
    for city_name, area_id in CITIES.items():
        print(f"Собираю вакансии для: {city_name}")
        items = fetch_python_vacancies(area_id, pages=2, per_page=50)  # можно увеличить pages
        avg = calc_avg_salary_from_items(items)
        results[city_name] = avg
    print("\nСредние зарплаты Python-разработчиков (в рублях):")
    for city, avg in results.items():
        if avg is None:
            print(f"{city}: нет данных")
        else:
            print(f"{city}: {avg:.2f}")


if __name__ == "__main__":
    task_b_compare_cities()
