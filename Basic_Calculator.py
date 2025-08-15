# ------------------ SIMPLE CALCULATOR PROGRAM ------------------

# Ask the user to enter the first number
num1 = float(input("Enter the first number: "))

# Ask the user to enter the second number
num2 = float(input("Enter the second number: "))

# Ask the user to enter the mathematical operation
# The user can type +, -, *, or /
operation = input("Enter an operation (+, -, *, /): ")

# Perform the operation based on the user's input
# and display the result in a nice format
if operation == "+":
    result = num1 + num2
    print(f"\n✨ {num1} + {num2} = {result} ✨")

elif operation == "-":
    result = num1 - num2
    print(f"\n✨ {num1} - {num2} = {result} ✨")

elif operation == "*":
    result = num1 * num2
    print(f"\n✨ {num1} × {num2} = {result} ✨")

elif operation == "/":
    # Check to avoid division by zero
    if num2 != 0:
        result = num1 / num2
        print(f"\n✨ {num1} ÷ {num2} = {result} ✨")
    else:
        print("\n⚠️ Error: Cannot divide by zero!")

else:
    # If the user enters an invalid operation
    print("\n⚠️ Invalid operation! Please use +, -, *, or /.")

# -------------------- END OF PROGRAM --------------------