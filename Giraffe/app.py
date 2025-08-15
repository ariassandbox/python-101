# This is my sandbox for the Learn Pyhton - Full Course by FreeCodeCamp.org

# importing math functions
from math import *

# first Hello World
print("Hello World")

# print a shape
print("    /|")
print("   / |")
print("  /  |")
print(" /___|")

# variables and data types
var_name = "Tom"
var_age = "48"
var_is_male = True
print("There once was a man named " + var_name + ", ")
print("he was " + var_age + " years old. ")

var_name = "Peter"

print("He really liked the name " + var_name + ", ")
print("but didn't like being " + var_age + ".")

# working with strings
phrase = "Giraffe\nAcademy"
print(phrase.lower())
print(phrase.isupper())
print(phrase.upper())
print(phrase.islower())
print(len(phrase))
print(phrase[0])
print(phrase.index("a"))

# working with numbers
print(3 * (4 + 5))
print(10 % 3)
my_num = 5
print(my_num)
print(str(my_num) + " is an integer")
print(abs(-5))
print(pow(3, 5))
print(max(3, 5))
print(min(3, 5))
print(round(3.5))

# imported functions from math
print(ceil(3.5))
print(sqrt(36))

# getting input
name = input("Enter your name: ")
age = input("How old are you? : ")
print("Hello, " + name + ". Welcome aboard! You are " + age + " years old.")
