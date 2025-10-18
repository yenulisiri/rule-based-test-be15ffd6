import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI  # Import actual classes from main.py


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_two_valid_floats(self):
        result = self.calculator.add(5.2, 3.8)
        self.assertEqual(result, 9.0)
        self.assertEqual(self.calculator.getResult(), 9.0)

    def test_add_two_large_floats(self):
        result = self.calculator.add(123456789.987654321, 987654321.123456789)
        self.assertAlmostEqual(result, 1111111111.11111111, places=8)
        self.assertAlmostEqual(self.calculator.getResult(), 1111111111.11111111, places=8)

    def test_subtract_two_positive_floats(self):
        result = self.calculator.subtract(10.5, 5.25)
        self.assertEqual(result, 5.25)
        self.assertEqual(self.calculator.getResult(), 5.25)

    def test_subtract_negative_from_positive(self):
        result = self.calculator.subtract(10.0, -5.0)
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.getResult(), 15.0)

    def test_multiply_two_positive_floats(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative(self):
        result = self.calculator.multiply(2.5, -4.0)
        self.assertEqual(result, -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_two_positive_floats(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_by_positive(self):
        result = self.calculator.divide(-10.0, 2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero_raises_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear_result(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)


class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5.0', '3.0', '6'])
    @patch('builtins.print')
    def test_add_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("5.0 + 3.0 = 8.0")

    @patch('builtins.input', side_effect=['2', '10.0', '5.0', '6'])
    @patch('builtins.print')
    def test_subtract_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 - 5.0 = 5.0")

    @patch('builtins.input', side_effect=['3', '2.5', '4.0', '6'])
    @patch('builtins.print')
    def test_multiply_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("2.5 * 4.0 = 10.0")

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '6'])
    @patch('builtins.print')
    def test_divide_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 / 2.0 = 5.0")

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '6'])
    @patch('builtins.print')
    def test_divide_by_zero_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Error: Cannot divide by zero")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_clear_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Calculator cleared. Result reset to 0.0")

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_invalid_choice_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Invalid choice. Please enter a number between 1 and 6.")

    @patch('builtins.input', side_effect=['1', 'abc', '5.0', '6'])
    @patch('builtins.print')
    def test_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Invalid input. Please enter a valid floating-point number.")

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_exit_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Goodbye!")

    @patch('builtins.input', side_effect=['1','1.000000001', '2.000000002','6'])
    @patch('builtins.print')
    def test_addition_maintains_precision(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("1.000000001 + 2.000000002 = 3.000000003")

    def test_calculator_ui_initialization_without_calculator(self):
        ui = CalculatorUI()
        self.assertIsInstance(ui.calculator, Calculator)
        self.assertEqual(ui.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['1', '5.0', '3.0', '1', '10.0', '2.0', '6'])
    @patch('builtins.print')
    def test_return_to_menu_after_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("5.0 + 3.0 = 8.0")
        mock_print.assert_any_call("10.0 + 2.0 = 12.0") # Check that we are able to do additional calculations after the 1st one
        self.assertEqual(self.calculator.getResult(), 12.0) #Check the result of 10 + 2 is stored in calculator