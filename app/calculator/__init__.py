from app.operations import Operations # We import the Operations class from the operations module, which contains our basic math functions.
def calculator(): # This is the main function for our calculator REPL (Read-Eval-Print Loop), which allows users to interact with the calculator through the command line.
    print("Welcome to the calculator REPL! Type 'exit' to quit") # We print a welcome message to the user, letting them know how to exit the calculator.
    while True: # We start an infinite loop, which will keep the calculator running until the user decides to exit.
        user_input = input("Enter an operation (add, subtract, multiply, divide) and two numbers, or 'exit' to quit: ") # We prompt the user to enter an operation and two numbers, or to type 'exit' if they want to quit the calculator.
        if user_input.lower() == 'exit': # If the user types 'exit', we break out of the loop, which will end the calculator program.
            print("Exiting Calculator.. Goodbye!") # We print a goodbye message to the user before exiting the calculator.
            break # We exit the loop, which ends the calculator program.
        try: # We try to parse the user's input. We expect the user to enter something like "add 5 3", where "add" is the operation and "5" and "3" are the numbers.
            operation, num1, num2 = user_input.split() # We split the user's input into three parts: the operation (like "add"), and the two numbers (like "5" and "3").
            num1, num2 = float(num1), float(num2) # We convert the two numbers from strings to floats, so we can perform mathematical operations on them. If the user enters something that can't be converted to a float, this will raise a ValueError, which we catch in the except block below.
        except ValueError: # If there was an error parsing the user's input (for example, if they didn't enter three parts, or if the numbers couldn't be converted to floats), we catch that error here.
            print("Invalid input. Please follow the format: <operation> <num1> <num2>") # We print an error message to the user, telling them that their input was invalid and reminding them of the correct format.
            continue  # This "continue" means: try again by going back to the top of the loop.

        if operation == 'add': # If the user entered "add" as the operation, we call the addition function from the Operations class to add the two numbers together.
            result = Operations.addition(num1, num2) # We call the addition function to add the two numbers together and store the result in the variable "result".
        elif operation == 'subtract': # If the user entered "subtract" as the operation, we call the subtraction function from the Operations class to subtract the second number from the first number.
            result = Operations.subtraction(num1, num2) # We call the subtraction function to subtract the second number from the first number and store the result in the variable "result".
        elif operation == 'multiply': # If the user entered "multiply" as the operation, we call the multiplication function from the Operations class to multiply the two numbers together.
            result = Operations.multiplication(num1, num2) # We call the multiplication function to multiply the two numbers together and store the result in the variable "result".
        elif operation == "divide": # If the user entered "divide" as the operation, we call the division function from the Operations class to divide the first number by the second number. We also need to handle the case where the user tries to divide by zero, which is not allowed.
            try: #  We try to perform the division operation. If the user tries to divide by zero, the division function will raise a ValueError, which we catch in the except block below.
                result = Operations.division(num1, num2)  # We call the division function to divide the two numbers.
            except ValueError as e: 
                # This part handles the case where someone tries to divide by zero, which we can't do.
                # The division function will throw an error if someone tries dividing by zero, and we catch that error here.
                print(e)  # Show the error message.
                continue  # Go back to the top of the loop and try again.
        else: # If the user entered an operation that we don't recognize (for example, if they typed "mod" or "power"), we show them an error message and go back to the top of the loop to try again.
            print(f"Unknown operation '{operation}'. Supported operations: add, subtract, multiply, divide.")
            continue  # Go back to the top of the loop and try again.

            # Finally, we print the result of the operation (for example, "Result: 8").
        print(f"Result: {result}") # We print the result of the operation to the user, so they can see the outcome of their calculation.