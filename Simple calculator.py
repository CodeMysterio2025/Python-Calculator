print("Calculator")

number1 = float(input("Enter your first number: "))
number2 = float(input("Enter your second number: "))

Addition = number1 + number2
Subtraction = number1 - number2
Multiplication = number1 * number2

# Safe division
if number2 != 0:
    Division = number1 / number2
    Modulus = number1 % number2
else:
    Division = "Undefined (Cannot divide by zero)"
    Modulus = "Undefined (Cannot divide by zero)"

Exponent = number1 ** number2

print("Addition:", Addition)
print("Subtraction:", Subtraction)
print("Multiplication:", Multiplication)
print("Division:", Division)
print("Exponent:", Exponent)
print("Modulus:", Modulus)
