# Day 3 Project: Continuous Converter with History (Lists + Loops)

def cny_to_bdt(yuan):
    return round(yuan * 19.431, 2)

def bdt_to_cny(taka):
    return round(taka / 19.431, 2)

def usd_to_bdt(usd):
    return round(usd * 125.29, 2)

def celsius_to_fahrenheit(celsius):
    return round((celsius * 9 / 5) + 32, 2)

def fahrenheit_to_celsius(fahrenheit):
    return round((fahrenheit - 32) * 5 / 9, 2)


history = []


while True:
    print("\n=== Smart Converter CLI (v2.0) ===")
    print("1. CNY (Yuan) to BDT (Taka)")
    print("2. BDT (Taka) to CNY (Yuan)")
    print("3. USD to BDT (Taka)")
    print("4. Celsius to Fahrenheit")
    print("5. Fahrenheit to Celsius")
    print("6. View Conversion History")
    print("7. Clear History")
    print("0. Exit")

    choice = input("\nChoose an option (0-7): ")

    if choice == "0":
        print("Goodbye! Keep coding.")
        break

    elif choice == "1":
        amount = float(input("Enter amount in CNY: "))
        record = f"{amount} CNY = {cny_to_bdt(amount)} BDT"
        print(record)
        history.append(record)

    elif choice == "2":
        amount = float(input("Enter amount in BDT: "))
        record = f"{amount} BDT = {bdt_to_cny(amount)} CNY"
        print(record)
        history.append(record)

    elif choice == "3":
        amount = float(input("Enter amount in USD: "))
        record = f"{amount} USD = {usd_to_bdt(amount)} BDT"
        print(record)
        history.append(record)

    elif choice == "4":
        temp = float(input("Enter temperature in Celsius: "))
        record = f"{temp}°C = {celsius_to_fahrenheit(temp)}°F"
        print(record)
        history.append(record)

    elif choice == "5":
        temp = float(input("Enter temperature in Fahrenheit: "))
        record = f"{temp}°F = {fahrenheit_to_celsius(temp)}°C"
        print(record)
        history.append(record)

    elif choice == "6":
        print(f"\n--- Conversion History (Total: {len(history)}) ---")
        if len(history) == 0:
            print("No conversions yet!")
        else:
            for item in history:
                print("-", item)

    elif choice == "7":
        history.clear()
        print("History cleared!")

    else:
        print("Invalid option! Please choose 0-7.")