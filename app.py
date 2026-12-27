class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b


first_number = int(input("Enter the first integer: "))
second_number = int(input("Enter the second integer: "))

calculator = Calculator()
print("Sum:", calculator.add(first_number, second_number))
print("Difference:", calculator.subtract(first_number, second_number))