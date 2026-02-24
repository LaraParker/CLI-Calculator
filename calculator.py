while True: 

    first_input = input("Enter the first number (or 'quit' to exit): ")
    if first_input.lower() == "quit":   
      break     
    
    first_number = int(first_input) 

    operation = input("Enter the operation (+, -, *, /): ")

    second_number = int(input("Enter the second number: "))

    if operation == "+":
      print(first_number + second_number)
    elif operation == "-":
      print(first_number - second_number)
    elif operation == "*":
      print(first_number * second_number)
    elif operation == "/":
      print(first_number / second_number)
    else:
      print("Invalid operation!") 
