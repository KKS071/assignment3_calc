""" tests/test_calculator.py """ # This file contains tests for the calculator REPL (Read-Eval-Print Loop) defined in app/calculator/__init__.py. We will use pytest to run these tests, and we will simulate user input using the monkeypatch fixture to test different scenarios in the calculator REPL. The tests include both positive cases (where we expect the calculator to return correct results) and negative cases (where we expect the calculator to handle errors gracefully).
import sys # We import the sys module to capture the output of the calculator REPL, which is printed to the console. We will redirect sys.stdout to a StringIO object to capture the output for our tests.
from io import StringIO # We import the StringIO class from the io module, which allows us to create an in-memory file-like object. We will use this to capture the output of the calculator REPL when we redirect sys.stdout to it. This way, we can verify that the calculator is printing the expected results and error messages during our tests.

from pytest import MonkeyPatch # We import the MonkeyPatch class from pytest, which allows us to simulate user input in our tests. We will use this to provide predefined inputs to the calculator REPL and capture its output for verification.
from app.calculator import calculator # We import the calculator function from the app.calculator module, which is the main function for our calculator REPL. This is the function we will be testing in this file.


# Helper function to capture print statements
def run_calculator_with_input(monkeypatch, inputs):
    """
    Simulates user input and captures output from the calculator REPL.
    
    :param monkeypatch: pytest fixture to simulate user input
    :param inputs: list of inputs to simulate
    :return: captured output as a string
    """
    input_iterator = iter(inputs)
    monkeypatch.setattr('builtins.input', lambda _: next(input_iterator)) # We use the monkeypatch fixture to replace the built-in input function with a lambda function that returns the next value from our inputs list each time it is called. This allows us to simulate user input in the calculator REPL without needing to actually type anything during the test. For example, if we provide the inputs ["add 2 3", "exit"], the first call to input() will return "add 2 3" and the second call will return "exit", allowing us to test the addition operation and then exit the calculator.

    # Capture the output of the calculator
    captured_output = StringIO()
    sys.stdout = captured_output # We redirect sys.stdout to our StringIO object, which will capture all the print statements from the calculator REPL. This allows us to verify that the calculator is printing the expected results and error messages during our tests. After we run the calculator function, we will reset sys.stdout back to its original value to avoid affecting other parts of our tests or code.
    calculator() # We call the calculator function, which will run the REPL and process the simulated user input we provided through monkeypatch. The output of the calculator will be captured in our StringIO object due to the redirection of sys.stdout.
    sys.stdout = sys.__stdout__  # Reset stdout
    return captured_output.getvalue()


# Positive Tests
def test_addition(monkeypatch: MonkeyPatch):
    """Test addition operation in REPL."""
    inputs = ["add 2 3", "exit"] # We define a list of inputs to simulate user interaction with the calculator REPL. In this case, we want to test the addition operation, so we provide the input "add 2 3" to add the numbers 2 and 3 together. After that, we provide the input "exit" to exit the calculator REPL. This allows us to test the addition functionality and then cleanly exit the REPL after the test.
    output = run_calculator_with_input(monkeypatch, inputs) # We call our helper function run_calculator_with_input, passing in the monkeypatch fixture and our list of inputs. This function will simulate the user input in the calculator REPL and capture the output that is printed to the console. The captured output will be returned as a string, which we can then analyze to verify that the addition operation worked correctly and that the expected result was printed.
    assert "Result: 5.0" in output # We assert that the output captured from the calculator REPL contains the expected result of "Result: 5.0", which indicates that the addition operation was performed correctly and the result was printed as expected. If this assertion fails, it means that either the addition operation did not work correctly or the output was not printed in the expected format.


def test_subtraction(monkeypatch: MonkeyPatch):
    """Test subtraction operation in REPL."""
    inputs = ["subtract 5 2", "exit"]
    output = run_calculator_with_input(monkeypatch, inputs)
    assert "Result: 3.0" in output


def test_multiplication(monkeypatch: MonkeyPatch):
    """Test multiplication operation in REPL."""
    inputs = ["multiply 4 5", "exit"]
    output = run_calculator_with_input(monkeypatch, inputs)
    assert "Result: 20.0" in output


def test_division(monkeypatch: MonkeyPatch):
    """Test division operation in REPL."""
    inputs = ["divide 10 2", "exit"]
    output = run_calculator_with_input(monkeypatch, inputs)
    assert "Result: 5.0" in output


# Negative Tests
def test_invalid_operation(monkeypatch: MonkeyPatch):
    """Test invalid operation in REPL."""
    inputs = ["modulus 5 3", "exit"]
    output = run_calculator_with_input(monkeypatch, inputs)
    assert "Unknown operation" in output


def test_invalid_input_format(monkeypatch: MonkeyPatch):
    """Test invalid input format in REPL."""
    inputs = ["add two three", "exit"]
    output = run_calculator_with_input(monkeypatch, inputs)
    assert "Invalid input. Please follow the format" in output


def test_division_by_zero(monkeypatch: MonkeyPatch):
    """Test division by zero in REPL."""
    inputs = ["divide 5 0", "exit"]
    output = run_calculator_with_input(monkeypatch, inputs)
    assert "Division by zero is not allowed" in output
