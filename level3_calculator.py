# level3_calculator.py
# CLI calculator using functions

def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    return "Error! Division by zero." if b == 0 else a / b

# CLI interaction
print("Choose operation: +, -, *, /")
op = input("Operation: ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if op == '+': print("Result:", add(num1, num2))
elif op == '-': print("Result:", subtract(num1, num2))
elif op == '*': print("Result:", multiply(num1, num2))
elif op == '/': print("Result:", divide(num1, num2))
else: print("Invalid operation")