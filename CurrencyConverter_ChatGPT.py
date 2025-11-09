import requests
import datetime

API_KEY = "8juraaxZMK8Vf8AsZMKJyKZ7LF5lpmD9"
BASE_URL = "https://api.apilayer.com/fixer/convert"
HEADERS = {
    "apikey": API_KEY
}

# العملات الشائعة
common_currencies = ['USD', 'EUR', 'GBP', 'JPY', 'SAR', 'AED', 'EGP', 'CAD']

def show_currency_help():
    print("\n💱 Common currencies:")
    print(", ".join(common_currencies))
    print("Or type any valid ISO currency code.\n")

def get_exchange_rate(from_currency, to_currency):
    url = f"{BASE_URL}?to={to_currency}&from={from_currency}&amount=1"
    response = requests.get(url, headers=HEADERS)
    if response.status_code != 200:
        return None
    data = response.json()
    return data.get('result')

def show_multiple_rates():
    base_currency = input("Enter a base currency to view its rates: ").upper()
    print(f"\n📊 Exchange rates for 1 {base_currency}:\n")
    for target in common_currencies:
        if target == base_currency:
            continue
        rate = get_exchange_rate(base_currency, target)
        if rate:
            print(f"1 {base_currency} = {rate:.4f} {target}")
        else:
            print(f"Failed to get rate for {base_currency} to {target}")
    print()

def convert_currency():
    show_currency_help()
    init_currency = input("Enter an initial currency (e.g. USD): ").upper()
    target_currency = input("Enter a target currency (e.g. EUR): ").upper()

    choice = input("Do you want to convert an amount? (y/n): ").lower()

    if choice == 'n':
        # عرض سعر الصرف فقط
        rate = get_exchange_rate(init_currency, target_currency)
        if rate:
            print(f"📊 Exchange Rate: 1 {init_currency} = {rate:.4f} {target_currency}\n")
        return

    while True:
        try:
            amount = float(input("Enter the amount: "))
            if amount <= 0:
                print("The amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("The amount must be a numeric value!")

    url = f"{BASE_URL}?to={target_currency}&from={init_currency}&amount={amount}"
    response = requests.get(url, headers=HEADERS)

    if response.status_code != 200:
        print("❌ Sorry, there was a problem. Please try again later.")
        return

    data = response.json()
    if 'result' not in data:
        print("❌ Unexpected response:", data)
        return

    converted_amount = data['result']
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"\n✅ {amount:.2f} {init_currency} = {converted_amount:.2f} {target_currency}")
    print(f"🕒 Converted on {now}\n")

    with open("conversion_history.txt", "a") as file:
        file.write(f"{now} - {amount:.2f} {init_currency} -> {converted_amount:.2f} {target_currency}\n")

# 🔁 القائمة الرئيسية
while True:
    print("\n💰 Currency Converter Menu:")
    print("1. Convert amount")
    print("2. Show exchange rate (1 unit)")
    print("3. Show exchange rates to multiple currencies")
    print("4. Exit")

    choice = input("Select an option (1-4): ").strip()

    if choice == '1':
        convert_currency()
    elif choice == '2':
        convert_currency()  # نفس الدالة تحتوي الخيار
    elif choice == '3':
        show_multiple_rates()
    elif choice == '4':
        print("👋 Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1–4.")
