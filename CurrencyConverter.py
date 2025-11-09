import requests

init_currency = input("Enter an initial currency (e.g. USD): ").upper()
target_currency = input("Enter a target currency (e.g. EUR): ").upper()

while True:
    try:
        amount = float(input("Enter the amount: "))
        if amount <= 0:
            print("The amount must be greater than 0.")
            continue
        break
    except ValueError:
        print("The amount must be a numeric value!")

url = (
    f"https://api.apilayer.com/fixer/convert?to={target_currency}"
    f"&from={init_currency}&amount={amount}"
)

headers = {
    "apikey": "8juraaxZMK8Vf8AsZMKJyKZ7LF5lpmD9"
}

response = requests.get(url, headers=headers)

if response.status_code != 200:
    print("Sorry, there was a problem. Please try again later.")
    quit()

data = response.json()

if 'result' not in data:
    print("Unexpected response:", data)
    quit()

converted_amount = data['result']
print(f'{amount:.2f} {init_currency} = {converted_amount:.2f} {target_currency}')
