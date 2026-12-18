def get_float(prompt):  # method for validating float input from user
    while True:
        user_input = input(prompt)

        try:
            number = float(user_input)
        except ValueError:
            print("Please enter a number, such as 1 or .05")
            continue
        if number <= 0:
            print("Please enter a number, such as 1 or .05")
            continue
        return number
