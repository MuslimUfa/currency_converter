"""
Day05 Project - Currency Converter (USD <-> EUR)
"""

import requests  # Для HTTP-запросов к API
import sys       # Для завершения программы при ошибках

# URL API Европейского Центрального Банка (через exchangerate.host)
API_URL = "https://api.exchangerate.host/latest"

def get_exchange_rate(base: str, target: str) -> float:
    """
    Получает курс валют с API.
    base: из какой валюты (например, 'USD')
    target: в какую валюту (например, 'EUR')
    return: курс обмена float
    """
    response = requests.get(API_URL, params={"base": base, "symbols": target})
    data = response.json()

    if "rates" not in data or target not in data["rates"]:
        print("Ошибка: не удалось получить курс валют.")
        sys.exit(1)

    return data["rates"][target]

def main():
    print("=== Конвертер валют USD <-> EUR ===")
    print("Выберите направление:")
    print("1. USD -> EUR")
    print("2. EUR -> USD")

    choice = input("Введите 1 или 2: ").strip()

    if choice == "1":
        amount = float(input("Введите сумму в USD: "))
        rate = get_exchange_rate("USD", "EUR")
        result = amount * rate
        print(f"{amount:.2f} USD = {result:.2f} EUR")

    elif choice == "2":
        amount = float(input("Введите сумму в EUR: "))
        rate = get_exchange_rate("EUR", "USD")
        result = amount * rate
        print(f"{amount:.2f} EUR = {result:.2f} USD")

    else:
        print("Неверный выбор.")

if __name__ == "__main__":
    main()
