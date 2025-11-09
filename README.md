# 💰 Currency Converter CLI 
This project is a **Python CLI currency converter** where users can convert amounts between currencies in real time. It also allows viewing exchange rates for single units or multiple currencies and keeps a **conversion history**. ---

📂 Project Structure
currency-converter/ │ ├── currency_converter.py ← Main Python script ├── README.md ← Project documentation └── conversion_history.txt ← Stores conversion history (auto-generated) --- ##
🚀 Run the Currency Converter Make sure you have **Python 3+** installed.

bash
python currency_converter.py
Users can convert amounts between any valid ISO currency codes.

Common currencies include: USD, EUR, GBP, JPY, SAR, AED, EGP, CAD.

The program keeps a history of conversions in conversion_history.txt.

💡 Example Usage

💰 Currency Converter Menu:

Convert amount

Show exchange rate (1 unit)

Show exchange rates to multiple currencies

Exit

Select an option (1-4): 1

💱 Common currencies:
USD, EUR, GBP, JPY, SAR, AED, EGP, CAD
Or type any valid ISO currency code.

Enter an initial currency (e.g. USD): USD
Enter a target currency (e.g. EUR): EUR
Do you want to convert an amount? (y/n): y
Enter the amount: 100

✅ 100.00 USD = 92.50 EUR
🕒 Converted on 2025-11-09 14:35:22

Would you like to perform another conversion? (Yes/No): no

Thanks for using the Currency Converter! 👋

🧩 Features
Convert amounts between any currencies using real-time exchange rates

Show exchange rate for 1 unit
Show exchange rates to multiple common currencies
Maintains conversion history in a text file
Friendly CLI interface with input validation
Displays timestamps for each conversion

🧑‍💻 Author
Created with ❤️ by _Abdelrahman Ismat_
