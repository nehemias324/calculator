"""
Filename: simple_calculator.py
Author: <Salvatierra, Nehemias>
Created: <08/28/2025>
Instructor: Holtslander
"""








num1 = input("Please input your first number without any commas.\n")
num2 = input("PLease input your second number without any commas. \n")

num1 = int(num1)
num2 = int(num2)

print(num1, num2, num1 + num2)
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")