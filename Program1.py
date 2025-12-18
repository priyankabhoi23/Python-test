# Problem-1: Create a small calculator which performs operations such as Addition, Subtraction, Multiplication and Division using class.
# Calculator inputs :> ‘a’, ‘b’ and ‘type of operation’
# Datatype :> ‘a’ = double, ‘b’ = double, ‘type of operation’ = string
 

class Calculator:
    def addition(self, a, b):
        return a + b

    def subtraction(self, a, b):
        return a - b

    def multiplication(self, a, b):
        return a * b

    def division(self, a, b):
        if b == 0:
            return "Error: Cannot divide by zero"
        return a / b

Result = Calculator()

operations = {
    "+": Result.addition,
    "add": Result.addition,
    "-": Result.subtraction,
    "subtract": Result.subtraction,
    "*": Result.multiplication,
    "multiply": Result.multiplication,
    "/": Result.division,
    "divide": Result.division
}

a = float(input("Enter first number: "))
op = input("Enter operation (+, -, *, / or add/subtract/multiply/divide): ").lower()
b = float(input("Enter second number: "))

if op in operations:
    print("Result:", operations[op](a, b))
else:
    print("Invalid operation")
