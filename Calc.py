print("========== MATH CALCULATOR ==========")

print("""====== MENU ======
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Quit
""")





while True:
    
    operator = input("Enter operator (1, 2, 3, 4, 5): ")
    
    if operator == '5':
        print("Exiting the calculator. Goodbye😁😁😁!")
        break
    
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    
    
    
    if operator == "1":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
        continue
    elif operator == "2":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
        continue
    elif operator == "3":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
        continue            
    else:
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            continue
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
        continue
