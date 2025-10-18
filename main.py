class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def Calculator(self):
        pass
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        self.result = a / b
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0

class CalculatorUI:
    def __init__(self, calculator: Calculator=None):
        self.calculator = calculator
    def CalculatorUI(self):
        pass
    def start(self) -> None:
        print("Welcome to the Python Calculator!")
        while True:
            self.showMenu()
            choice = input("Enter your choice (1-6): ").strip()
            if choice == '6':
                print("Goodbye!")
                break
            self.performCalculation(choice)
    def showMenu(self) -> None:
        print("\n--- Calculator Menu ---")
        print(f"Current Result: {self.calculator.getResult()}")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear")
        print("6. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.")
    def performCalculation(self, choice: str) -> None:
        if choice == '1':
            num1 = self.getNumberInput("Enter first number: ")
            num2 = self.getNumberInput("Enter second number: ")
            result = self.calculator.add(num1, num2)
            print(f"{num1} + {num2} = {result}")
        elif choice == '2':
            num1 = self.getNumberInput("Enter first number: ")
            num2 = self.getNumberInput("Enter second number: ")
            result = self.calculator.subtract(num1, num2)
            print(f"{num1} - {num2} = {result}")
        elif choice == '3':
            num1 = self.getNumberInput("Enter first number: ")
            num2 = self.getNumberInput("Enter second number: ")
            result = self.calculator.multiply(num1, num2)
            print(f"{num1} * {num2} = {result}")
        elif choice == '4':
            num1 = self.getNumberInput("Enter first number: ")
            num2 = self.getNumberInput("Enter second number: ")
            try:
                result = self.calculator.divide(num1, num2)
                print(f"{num1} / {num2} = {result}")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == '5':
            self.calculator.clear()
            print("Calculator cleared. Result reset to 0.0")
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

