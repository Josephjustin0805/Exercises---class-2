#Write a program that takes your name as input and prints a personalized greeting along with a calculation of your birth year.



name = input("What is your name?: ")

age = int(input("How old are you?: "))

current_year = 2025

birth_year = current_year - age

print("Hello, nice to meet you", name )
print("You were probably born in", str(birth_year))

