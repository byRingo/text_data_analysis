import requests

API_URL = "https://api.hh.ru/vacancies"

# Перевод в рубли (примерные коэффициенты, можешь поправить под задание)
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


def task_a_average_salary():
    params = {
        "industry": 7,
        "per_page": 10,
        "page": 0
    }
    resp = requests.get(API_URL, params=params)
    data = resp.json()

    salaries = []
    for item in data.get("items", []):
        rub_salary = extract_salary_to_rub(item.get("salary"))
        if rub_salary is not None:
            salaries.append(rub_salary)

    if not salaries:
        print("Нет вакансий с указанной зарплатой")
        return

    avg_salary = sum(salaries) / len(salaries)
    print(f"Средняя зарплата по выборке (в рублях): {avg_salary:.2f}")


if __name__ == "__main__":
    task_a_average_salary()
