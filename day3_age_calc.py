# Day 3: Numbers, strings, operators, input()

current_year = 2026

name = input("Enter your name: ").strip()
city = input("Enter your city: ").strip()
birth_year = int(input("Enter your birth year: ").strip())

age = current_year - birth_year

print("\nMy name is", name.capitalize())
print("Uppercase:", name.upper(), "| Length:", len(name))
print("I live in", city.capitalize())
print("My age is", age)
print("Age in 5 years:", age + 5)