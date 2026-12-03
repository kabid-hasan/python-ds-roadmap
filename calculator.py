# Day 2 Project: CLI Currency & Temperature Converter

def cny_to_bdt(yuan) :
    return round (yuan*19.431, 2)

def bdt_to_cny(taka) :
    return round (taka/19.431, 2) 

def usd_to_bdt (usd):
    return round (usd *125.29,2)

def celsius_to_fahrenheit(celsius):
    return round((celsius * 9 / 5) + 32, 2)

def fahrenheit_to_celsius(fahrenheit):
    return round((fahrenheit - 32) * 5 / 9, 2)


print("=== Smart Converter CLI ===")
print("1. CNY (Yuan) to BDT (Taka)")
print("2. BDT (Taka) to CNY (Yuan)")
print("3. USD to BDT (Taka)")
print("4. Celsius to Fahrenheit")
print("5. Fahrenheit to Celsius")


choice = input("\nChoose an option (1-5): ")


if choice == "1":
    amount = float(input("Enter amount in CNY: "))
    print(f"{amount} CNY = {cny_to_bdt(amount)} BDT")

elif choice == "2":
    amount = float(input("Enter amount in bdt: "))
    print(f"{amount} bdt = {bdt_to_cny(amount)} cny") 


elif choice == "3":
    amount = float(input("Enter amount in USD: "))
    print(f"{amount} USD = {usd_to_bdt(amount)} BDT")

elif choice == "4":
    temp = float(input("Enter temperature in Celsius: "))
    print(f"{temp}°C = {celsius_to_fahrenheit(temp)}°F")

elif choice == "5":
    temp = float(input("Enter temperature in Fahrenheit: "))
    print(f"{temp}°F = {fahrenheit_to_celsius(temp)}°C")

else:
    print("Invalid option! Please run again and choose 1-4.")