import requests

def get_rate(base, target):
    try:
        # Используем альтернативный API без ключа
        api_url = f"https://api.frankfurter.app/latest?from={base}&to={target}"
        response = requests.get(api_url)
        data = response.json()
        
        # Проверяем успешность запроса
        if "rates" in data and target in data["rates"]:
            return data["rates"][target]
        else:
            print(f"Ошибка API: {data.get('error', 'Unknown error')}")
            return None
        
    except Exception as e:
        print("Ошибка при получении курса:", e)
        return None

def main():
    print("=== Конвертер валют (USD <-> EUR) ===")
    print("1. USD -> EUR")
    print("2. EUR -> USD")
    choice = input("Выберите вариант (1/2): ")

    if choice == "1":
        amount = float(input("Введите сумму в USD: "))
        rate = get_rate("USD", "EUR")
        if rate:
            print(f"{amount} USD = {amount * rate:.2f} EUR")
        else:
            print("Не удалось получить курс USD -> EUR. Проверьте интернет.")
            
    elif choice == "2":
        amount = float(input("Введите сумму в EUR: "))
        rate = get_rate("EUR", "USD")
        if rate:
            print(f"{amount} EUR = {amount * rate:.2f} USD")
        else:
            print("Не удалось получить курс EUR -> USD. Проверьте интернет.")
    else:
        print("Неверный выбор!")

if __name__ == "__main__":
    main()