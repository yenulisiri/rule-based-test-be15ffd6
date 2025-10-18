# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers (FR-001).",
      "The system shall perform subtraction of two floating-point numbers (FR-002).",
      "The system shall perform multiplication of two floating-point numbers (FR-003).",
      "The system shall perform division of two floating-point numbers (FR-004).",
      "The system shall maintain the current calculation result (FR-005).",
      "The system shall provide functionality to reset the calculator state (FR-006).",
      "The system shall display a menu with available operations, including the current result (FR-007).",
      "The system shall handle user menu selection (choices 1-6) and validate floating-point number input (FR-008).",
      "The system shall execute selected operations, get two numbers from the user, and display results in 'num1 operator num2 = result' format (FR-009).",
      "The system shall manage application startup (welcome message, main loop entry) and termination (graceful exit, goodbye message) (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "Application shall not exceed 50MB of RAM.",
      "Application shall start within 3 seconds.",
      "System shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "System shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "System shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to main menu after each operation.",
      "Application shall follow object-oriented design principles.",
      "Business logic shall be separated from user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "User",
          "message": "Display Menu (options 1-6) and Current Result"
        },
        {
          "order": 4,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select '1' (Addition)"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter first number:\")"
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter '10.0'"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter second number:\")"
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter '5.0'"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(10.0, 5.0)"
        },
        {
          "order": 10,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return 15.0 (sum)"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 12,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return 15.0"
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "User",
          "message": "Display '10.0 + 5.0 = 15.0'"
        },
        {
          "order": 14,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC1"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC2"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC3"
          },
          {
            "name": "Perform Division",
            "alias": "UC4"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC5"
          },
          {
            "name": "Display Menu",
            "alias": "UC6"
          },
          {
            "name": "Handle User Input",
            "alias": "UC7"
          },
          {
            "name": "Execute Selected Operation",
            "alias": "UC8"
          },
          {
            "name": "Manage Application Lifecycle",
            "alias": "UC9"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC6"
        },
        {
          "from": "A1",
          "to": "UC7"
        },
        {
          "from": "A1",
          "to": "UC8"
        },
        {
          "from": "A1",
          "to": "UC9"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-be15ffd6/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-be15ffd6/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
