rates = {
    "USD": 125.29,
    "CNY": 19.431,
    "EUR": 135.80
}
history = []

while True:
    print("\n--- Day 4 Dictionary Converter ---")
    print("1. Convert Currency to BDT")
    print("2. View All Rates")
    print("3. Add or Update Rate")
    print("4. View History")
    print("0. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        currency = input("Enter currency (USD, CNY, EUR): ").strip().upper()
        rate = rates.get(currency)

        if rate is not None:
            amount = float(input(f"Enter amount in {currency}: "))
            bdt = round(amount * rate, 2)
            result = f"{amount} {currency} = {bdt} BDT"
            print("Result:", result)
            history.append(result)
        else:
            print("Currency not supported! Try again.")

    elif choice == "2":
        print("\nAvailable Rates (to BDT):")
        for code, rate in rates.items():
            print(f"- {code}: {rate}")

    elif choice == "3":
        new_code = input("Enter new currency code (e.g. GBP): ").strip().upper()
        new_rate = float(input(f"Enter 1 {new_code} to BDT rate: "))
        rates[new_code] = new_rate
        print(f"Saved! 1 {new_code} = {new_rate} BDT")

    elif choice == "4":
        print("\nConversion History:")
        if not history:
            print("No conversions yet.")
        for item in history:
            print("-", item)

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid option! Please choose 0-4.")