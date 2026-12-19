# ITCS102 FINAL PROJECT - PYTHON FUNDAMENTALS
# Interactive Menu Program

def pause():
    input("\nPress Enter to continue...")



def print_statements():
    while True:
        print("\n--- PRINT STATEMENTS ---")
        print("1. Hello World and multiple values")
        print("2. Print formatting and end parameter")
        print("3. Escape sequences")
        print("4. Formatted shopping receipt")
        print("0. Back to main menu")
        choice = input("Choose an example: ")

        if choice == "1":
            print("Hello, World!")
            print("Name:", "Alex", "| Course:", "BSIT")
            print("Items:", 3, "Total:", 150)
        elif choice == "2":
            print("\nShopping list:")
            print("Rice", end=" | ")
            print("Eggs", end=" | ")
            print("Milk")
            print("The end parameter changes what print() places after its output.")
        elif choice == "3":
            print("First line\nSecond line")
            print("Name:\tAlex")
            print("This is a backslash: \\")
            print('She said, "Hello!"')
            print("The \\n escape sequence starts a new line.")
        elif choice == "4":
            item = input("Item name: ")
            price = float(input("Item price: PHP "))
            quantity = int(input("Quantity: "))
            total = price * quantity
            print("\n------ RECEIPT ------")
            print(f"Item: {item}")
            print(f"Price: PHP {price:.2f}")
            print(f"Quantity: {quantity}")
            print(f"Total: PHP {total:.2f}")
            print("---------------------")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")
        pause()


def variables():
    while True:
        print("\n--- VARIABLES AND INPUT ---")
        print("1. Different data types")
        print("2. Get input and check its type")
        print("3. Assignment and string assignment")
        print("4. Input validation with try and except")
        print("0. Back to main menu")
        choice = input("Choose an example: ")

        if choice == "1":
            age = 19
            temperature = 36.5
            name = "Alex"
            is_student = True
            print("Age:", age, "| Type:", type(age))
            print("Temperature:", temperature, "| Type:", type(temperature))
            print("Name:", name, "| Type:", type(name))
            print("Is student:", is_student, "| Type:", type(is_student))
        elif choice == "2":
            number = float(input("Enter a number: "))
            print("The value is:", number)
            print("The data type is:", type(number))
            print("Number plus 10:", number + 10)
        elif choice == "3":
            total = 100
            print("Starting amount:", total)
            add_money = float(input("Amount to add: PHP "))
            total += add_money
            print("After adding:", total)
            hobbies = ""
            first = input("Enter one hobby: ")
            second = input("Enter another hobby: ")
            hobbies += first + ", "
            hobbies += second
            print("Your hobbies are:", hobbies)
        elif choice == "4":
            try:
                number = int(input("Enter a whole number: "))
                print("You entered:", number)
            except ValueError:
                print("Invalid input. Please enter a whole number.")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")
        pause()


def operators():
    while True:
        print("\n--- OPERATORS ---")
        print("1. Arithmetic operators")
        print("2. Assignment operators")
        print("3. Relational operators")
        print("4. Everyday-life calculations")
        print("0. Back to main menu")
        choice = input("Choose an example: ")

        if choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Addition:", a + b)
            print("Subtraction:", a - b)
            print("Multiplication:", a * b)
            if b != 0:
                print("Division:", a / b)
                print("Floor division:", a // b)
                print("Modulo:", a % b)
            else:
                print("Division, floor division, and modulo by zero are not allowed.")
            print("Exponent:", a ** b)
        elif choice == "2":
            result = 10
            print("Starting value:", result)
            result += 5
            print("After += 5:", result)
            result -= 2
            print("After -= 2:", result)
            result *= 3
            print("After *= 3:", result)
            result /= 2
            print("After /= 2:", result)
        elif choice == "3":
            x = float(input("Enter value of X: "))
            y = float(input("Enter value of Y: "))
            print("X is greater than Y:", x > y)
            print("X is less than Y:", x < y)
            print("X is greater than or equal to Y:", x >= y)
            print("X is less than or equal to Y:", x <= y)
            print("X is not equal to Y:", x != y)
            print("X is equal to Y:", x == y)
        elif choice == "4":
            budget = float(input("Your shopping budget: PHP "))
            price = float(input("Price of one item: PHP "))
            quantity = int(input("Quantity: "))
            total = price * quantity
            change = budget - total
            print(f"Total cost: PHP {total:.2f}")
            if change >= 0:
                print(f"Remaining money: PHP {change:.2f}")
            else:
                print(f"Money needed: PHP {-change:.2f}")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")
        pause()


def conditionals():
    while True:
        print("\n--- CONDITIONAL STATEMENTS ---")
        print("1. if, elif, and else")
        print("2. Nested if statements")
        print("3. Logical operators: and, or, not")
        print("4. Shipping cost calculator")
        print("0. Back to main menu")
        choice = input("Choose an example: ")

        if choice == "1":
            grade = float(input("Enter your grade: "))
            if grade >= 90:
                print("Excellent!")
            elif grade >= 80:
                print("Very good!")
            elif grade >= 75:
                print("Passed.")
            else:
                print("Failed.")
        elif choice == "2":
            age = int(input("Enter your age: "))
            has_id = input("Do you have a valid ID? (yes/no): ").lower()
            if age >= 18:
                if has_id == "yes":
                    print("You may proceed with the registration.")
                else:
                    print("Please present a valid ID.")
            else:
                print("You must be at least 18 years old.")
        elif choice == "3":
            age = int(input("Enter your age: "))
            has_ticket = input("Do you have a ticket? (yes/no): ").lower() == "yes"
            is_guest = input("Are you an invited guest? (yes/no): ").lower() == "yes"

            print("Adult AND has ticket:", age >= 18 and has_ticket)
            print("Has ticket OR is invited:", has_ticket or is_guest)
            print("Is NOT a minor:", not (age < 18))
        elif choice == "4":
            weight = float(input("Package weight in kg: "))
            distance = float(input("Delivery distance in km: "))
            express = input("Express delivery? (yes/no): ").lower() == "yes"
            international = input("International delivery? (yes/no): ").lower() == "yes"

            cost = (weight * 2.50) + (distance * 0.15)
            if international and express:
                cost = cost * 1.40 + 50
            elif express or (international and weight > 20):
                cost = cost * 1.20 + 25
            elif weight > 30 or distance > 1000:
                cost += 30
            print(f"Estimated shipping cost: PHP {cost:.2f}")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")
        pause()


def loops():
    while True:
        print("\n--- LOOPS ---")
        print("1. for loop with range()")
        print("2. while loop with break")
        print("3. continue statement")
        print("4. Nested loops: number pattern")
        print("5. Nested loops: X pattern")
        print("0. Back to main menu")
        choice = input("Choose an example: ")

        if choice == "1":
            print("\nCounting from 1 to 5:")
            for number in range(1, 6):
                print(number)
        elif choice == "2":
            total = 0
            while True:
                number = int(input("Enter an amount to add (0 to stop): "))
                if number == 0:
                    break
                total += number
            print("Total amount:", total)
        elif choice == "3":
            print("Even numbers from 1 to 10:")
            for number in range(1, 11):
                if number % 2 != 0:
                    continue
                print(number)
        elif choice == "4":
            rows = int(input("How many rows? "))
            for row in range(1, rows + 1):
                for column in range(row):
                    print(row, end=" ")
                print()
        elif choice == "5":
            rows = int(input("Enter an odd number of rows for the X pattern: "))
            for row in range(rows):
                for column in range(rows):
                    if row == column or row + column == rows - 1:
                        print("*", end="")
                    else:
                        print(" ", end="")
                print()
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")
        pause()


def lists():
    while True:
        print("\n--- LISTS AND DICTIONARIES ---")
        print("1. List basics and indexing")
        print("2. Add and remove list items")
        print("3. List slicing and searching")
        print("4. Loop through a list")
        print("5. Dictionary basics")
        print("6. Nested data structure")
        print("0. Back to main menu")
        choice = input("Choose an example: ")

        if choice == "1":
            foods = ["Rice", "Chicken", "Fish", "Pasta"]
            print("Food list:", foods)
            print("First item:", foods[0])
            print("Last item:", foods[-1])
            print("Number of items:", len(foods))
        elif choice == "2":
            groceries = ["Rice", "Eggs", "Milk"]
            print("Starting list:", groceries)
            groceries.append("Bread")
            print("After append:", groceries)
            groceries.insert(1, "Coffee")
            print("After insert:", groceries)
            groceries.remove("Eggs")
            print("After remove:", groceries)
            removed_item = groceries.pop()
            print("Item removed using pop():", removed_item)
            print("Final list:", groceries)
        elif choice == "3":
            subjects = ["Programming", "Math", "English", "Science", "PE"]
            print("Subjects:", subjects)
            print("First three:", subjects[0:3])
            print("Last two:", subjects[-2:])
            search = input("Search for a subject: ")
            if search in subjects:
                print(search, "is in the list.")
            else:
                print(search, "was not found.")
            subjects.reverse()
            print("Reversed list:", subjects)
        elif choice == "4":
            names = ["Ana", "Ben", "Carlo", "Dana"]
            for name in names:
                print("Classmate:", name)
        elif choice == "5":
            student = {
                "name": "Alex",
                "course": "BSIT",
                "year": 1
            }
            print("Student record:", student)
            print("Name:", student["name"])
            student["section"] = "1B"
            print("Updated record:", student)
            print("Dictionary keys:", student.keys())
            print("Dictionary values:", student.values())
            print("Dictionary items:", student.items())
        elif choice == "6":
            students = {
                "student1": {"name": "Ana", "grade": 92},
                "student2": {"name": "Ben", "grade": 88}
            }
            for student_id, details in students.items():
                print(student_id)
                print("Name:", details["name"])
                print("Grade:", details["grade"])
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")
        pause()


def functions():
    while True:
        print("\n--- FUNCTIONS ---")
        print("1. Function without parameters")
        print("2. Function with parameters")
        print("3. Function with a return value")
        print("4. Function used in a calculation")
        print("5. Factorial function")
        print("6. Draw a box using a function")
        print("7. Import and use a module")
        print("0. Back to main menu")
        choice = input("Choose an example: ")

        if choice == "1":
            def show_message():
                print("Welcome to the Python fundamentals reviewer!")

            show_message()
        elif choice == "2":
            def greet(name):
                print("Hello,", name + "!")

            person = input("Enter your name: ")
            greet(person)
        elif choice == "3":
            def calculate_total(price, quantity):
                return price * quantity

            item_price = float(input("Enter item price: PHP "))
            item_quantity = int(input("Enter quantity: "))
            total = calculate_total(item_price, item_quantity)
            print(f"Total cost: PHP {total:.2f}")
        elif choice == "4":
            def calculate_area(length, width):
                return length * width

            def display_area(area):
                print("Rectangle area:", area)

            length = float(input("Enter rectangle length: "))
            width = float(input("Enter rectangle width: "))
            result = calculate_area(length, width)
            display_area(result)
        elif choice == "5":
            def factorial(number):
                answer = 1
                for value in range(number, 0, -1):
                    answer *= value
                return answer

            number = int(input("Enter a non-negative whole number: "))
            if number < 0:
                print("Factorial is not defined for negative numbers.")
            else:
                print("Factorial:", factorial(number))
        elif choice == "6":
            def draw_box(size):
                for row in range(size):
                    for column in range(size):
                        if row == 0 or row == size - 1 or column == 0 or column == size - 1:
                            print("*", end=" ")
                        else:
                            print(" ", end=" ")
                    print()

            size = int(input("Enter box size (at least 2): "))
            if size >= 2:
                draw_box(size)
            else:
                print("Please enter a size of 2 or greater.")
        elif choice == "7":
            import math

            number = float(input("Enter a number: "))
            if number >= 0:
                print("Square root:", math.sqrt(number))
                print("Rounded value:", math.ceil(number))
            else:
                print("Cannot calculate the square root of a negative number.")
        elif choice == "0":
            break
        else:
            print("Invalid choice. Please try again.")
        pause()



def business_loan_system():
    print("\n====================================")
    print("       BUSINESS LOANING SYSTEM")
    print("====================================")
    print("This is a school project simulation.")
    print("Its approval rules and rates are not real bank policies.\n")

    name = input("Applicant full name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        pause()
        return

    age = int(input("Applicant age: "))
    business_name = input("Business name: ").strip()
    business_type = input("Business type (e.g. retail, food, services): ").strip()
    sector = input("Business sector (public/private): ").strip().lower()
    revenue = float(input("Annual business revenue (PHP): "))
    employees = int(input("Number of employees: "))
    salary = float(input("Average annual salary per employee (PHP): "))
    operating = input("Is the business currently operating? (yes/no): ").strip().lower()

    print("\n--- ELIGIBILITY ASSESSMENT ---")
    print("Applicant:", name)
    print("Business:", business_name)

    eligible = True

    if age < 18:
        print("Not qualified: applicant must be at least 18 years old.")
        eligible = False
    if revenue < 120000:
        print("Not qualified: annual revenue must be at least PHP 120,000.")
        eligible = False
    if operating != "yes":
        print("Not qualified: business must be operational.")
        eligible = False
    if employees < 0 or salary < 0:
        print("Invalid employee or salary information.")
        eligible = False
    if business_name == "" or business_type == "":
        print("Business name and type are required.")
        eligible = False
    if sector not in ["public", "private"]:
        print("Business sector must be public or private.")
        eligible = False

    if not eligible:
        print("\nAPPLICATION DENIED.")
        pause()
        return

    print("\nAPPLICATION APPROVED!")
    print("Your applicant account has been created.")

    account_number = "BL-" + name.replace(" ", "").upper()[:4] + str(age) + str(int(revenue) % 1000)
    print("Account number:", account_number)

    print("\n--- LOAN CONFIGURATION ---")
    loan_amount = float(input("Enter desired loan amount (PHP): "))
    if loan_amount <= 0:
        print("Loan amount must be greater than zero.")
        pause()
        return

    print("\nLoan duration:")
    print("1. Months")
    print("2. Years")
    duration_choice = input("Choose duration type: ")

    if duration_choice == "1":
        duration_months = int(input("Enter number of months: "))
    elif duration_choice == "2":
        years = int(input("Enter number of years: "))
        duration_months = years * 12
    else:
        print("Invalid duration choice.")
        pause()
        return

    if duration_months <= 0:
        print("Loan duration must be greater than zero.")
        pause()
        return

    print("\nRepayment type:")
    print("1. Installment")
    print("2. Balloon payment")
    payment_type = input("Choose repayment type: ")

    if payment_type not in ["1", "2"]:
        print("Invalid repayment type.")
        pause()
        return

    annual_rate = 0.08
    total_interest = loan_amount * annual_rate * (duration_months / 12)
    total_payable = loan_amount + total_interest

    if payment_type == "1":
        monthly_payment = total_payable / duration_months
        repayment_name = "Installment"
    else:
        monthly_payment = 0
        repayment_name = "Balloon payment"

    print("\n--- DISBURSEMENT METHOD ---")
    print("You may select one or more methods.")
    print("1. AMEX")
    print("2. J.P. Morgan")
    print("3. VISA")
    print("4. Discover")
    print("5. UnionPay")
    print("6. JCB")
    print("7. Cash")
    methods = ["AMEX", "J.P. Morgan", "VISA", "Discover",
               "UnionPay", "JCB", "Cash"]
    selected_methods = []

    while True:
        print("\nSelected methods:", selected_methods)
        method_choice = input("Select method number (0 to finish): ")
        if method_choice == "0":
            break
        if method_choice.isdigit():
            method_number = int(method_choice)
            if 1 <= method_number <= len(methods):
                method = methods[method_number - 1]
                if method not in selected_methods:
                    selected_methods.append(method)
                else:
                    print("That method is already selected.")
            else:
                print("Invalid method number.")
        else:
            print("Please enter a number.")

    if len(selected_methods) == 0:
        print("At least one disbursement method must be selected.")
        pause()
        return

    online_count = len(selected_methods)
    cash_selected = "Cash" in selected_methods
    processing_hours = 2 + (online_count - 1) * 1
    if cash_selected:
        processing_hours += 24

    print("\n--- LOAN SUMMARY ---")
    print("Applicant:", name)
    print("Business:", business_name)
    print("Business type:", business_type)
    print("Sector:", sector.title())
    print("Annual revenue: PHP", format(revenue, ",.2f"))
    print("Employees:", employees)
    print("Average annual salary: PHP", format(salary, ",.2f"))
    print("Estimated annual payroll: PHP", format(employees * salary, ",.2f"))
    print("Account number:", account_number)
    print("Loan amount: PHP", format(loan_amount, ",.2f"))
    print("Duration:", duration_months, "months")
    print("Repayment type:", repayment_name)
    print("Simulated annual interest rate: 8%")
    print("Total interest: PHP", format(total_interest, ",.2f"))
    print("Total amount payable: PHP", format(total_payable, ",.2f"))

    if payment_type == "1":
        print("Monthly installment: PHP", format(monthly_payment, ",.2f"))
    else:
        print("Balloon payment due at end: PHP", format(total_payable, ",.2f"))

    print("Disbursement methods:", ", ".join(selected_methods))
    print("Estimated processing time:", processing_hours, "hours")

    grace_days = max(1, int(duration_months * 30 * 0.10))
    print("\n--- REPAYMENT INFORMATION ---")
    print("Grace period:", grace_days, "days (10% of the loan duration).")
    print("If a scheduled payment remains unpaid after the grace period,")
    print("a simulated late fee of 2% of the overdue amount is added.")
    print("This fee is only a project example, not a real lending rule.")

    if payment_type == "1":
        print("\nWould you like to simulate a payment now?")
        pay_now = input("Enter yes or no: ").strip().lower()
        if pay_now == "yes":
            paid = float(input("Enter payment amount (PHP): "))
            if paid < 0:
                print("Payment cannot be negative.")
            elif paid >= monthly_payment:
                print("Installment paid. Remaining loan balance: PHP",
                      format(max(0, total_payable - paid), ",.2f"))
            else:
                remaining_installment = monthly_payment - paid
                print("Remaining installment: PHP",
                      format(remaining_installment, ",.2f"))
                grace_passed = input(
                    "Has the 10% grace period already passed? (yes/no): "
                ).strip().lower()

                if grace_passed == "yes":
                    late_fee = remaining_installment * 0.02
                    print("Simulated late fee: PHP", format(late_fee, ",.2f"))
                    print("Amount needed to settle this installment: PHP",
                          format(remaining_installment + late_fee, ",.2f"))
                else:
                    print("No late fee yet. The grace period is still active.")
    else:
        print("\nThe full balloon amount is due at the end of the loan term.")

    print("\nThank you for using the Business Loaning System.")
    pause()


def main_menu():
    while True:
        print("\n====================================")
        print("       PYTHON FUNDAMENTALS MENU")
        print("====================================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. My Own Python Program")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            print_statements()
        elif choice == "2":
            variables()
        elif choice == "3":
            operators()
        elif choice == "4":
            conditionals()
        elif choice == "5":
            loops()
        elif choice == "6":
            lists()
        elif choice == "7":
            functions()
        elif choice == "8":
            business_loan_system()
        elif choice == "0":
            print("\nThank you for using the program!")
            break
        else:
            print("Invalid choice. Please select from the menu.")
            pause()


main_menu()
