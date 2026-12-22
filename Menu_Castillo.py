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
    print("          LOANING SYSTEM")
    print("====================================")
    print("This is a school project simulation.")
    print("Its approval rules and rates are not real bank policies.\n")

    def get_number(prompt, number_type=float):
        while True:
            try:
                value = number_type(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid number.")

    print("Applicant Type:")
    print("1. Natural Person")
    print("2. Juridical Person")
    applicant_type = input("Choose applicant type: ").strip()

    while applicant_type not in ["1", "2"]:
        print("Invalid choice. Please select 1 or 2.")
        applicant_type = input("Choose applicant type: ").strip()

    name = input("Applicant full name: ").strip()
    while name == "":
        print("Name cannot be empty.")
        name = input("Applicant full name: ").strip()

    age = get_number("Applicant age: ", int)
    while age < 0:
        print("Age cannot be negative.")
        age = get_number("Applicant age: ", int)

    business_name = ""
    business_type = ""
    sector_name = ""
    classification = ""
    revenue = 0
    employees = 0
    salary = 0
    annual_rate = 0

    if applicant_type == "1":
        print("\n--- NATURAL PERSON LOAN ---")
        print("1. Consumption Loan")
        print("2. Productive and Commercial Loan")
        loan_purpose = input("Choose loan purpose: ").strip()

        while loan_purpose not in ["1", "2"]:
            print("Invalid choice. Please select 1 or 2.")
            loan_purpose = input("Choose loan purpose: ").strip()

        if age < 18:
            print("\nAPPLICATION DENIED.")
            print("Applicant must be at least 18 years old.")
            pause()
            return

        if loan_purpose == "1":
            annual_rate = 0.08
            purpose_name = "Consumption Loan"
        else:
            annual_rate = 0.11
            purpose_name = "Productive and Commercial Loan"

    else:
        print("\n--- JURIDICAL PERSON LENDING THRESHOLDS ---")
        print("Minimum annual revenue: PHP 1,000,000.00")
        print("Minimum loan amount: PHP 100,000.00")
        print("Annual revenue brackets:")
        print("1. PHP 1,000,000 to below PHP 2,500,000")
        print("2. PHP 2,500,000 to below PHP 7,500,000")
        print("3. PHP 7,500,000 to below PHP 15,000,000")
        print("4. PHP 15,000,000 to below PHP 45,000,000")
        print("5. PHP 45,000,000 to below PHP 75,000,000")
        print("6. PHP 75,000,000 to PHP 100,000,000")
        print("7. Above PHP 100,000,000")
        print("\nANNUAL REVENUE INTEREST DISCOUNTS")
        print("PHP 1M to below PHP 2.5M: 0.00% discount")
        print("PHP 2.5M to below PHP 7.5M: 0.25% discount")
        print("PHP 7.5M to below PHP 15M: 0.50% discount")
        print("PHP 15M to below PHP 45M: 0.75% discount")
        print("PHP 45M to below PHP 75M: 1.00% discount")
        print("PHP 75M to PHP 100M: 1.25% discount")
        print("Above PHP 100M: 1.50% discount")
        print("These are lender reference thresholds and rate discounts for this project simulation.\n")

        print("--- CORPORATE REPRESENTATIVE ---")
        print("1. Chief Executive Officer (CEO)")
        print("2. President")
        print("3. Vice President")
        print("4. Chief Financial Officer (CFO)")
        print("5. Chief Operating Officer (COO)")
        print("6. Managing Director")
        print("7. Other")
        position_choice = input("Choose your corporate position: ").strip()

        while position_choice not in ["1", "2", "3", "4", "5", "6", "7"]:
            print("Invalid choice. Please select from 1 to 7.")
            position_choice = input("Choose your corporate position: ").strip()

        if position_choice == "7":
            print("\nAPPLICATION DENIED.")
            print("Only the listed high-ranking corporate positions are accepted.")
            pause()
            return

        positions = [
            "Chief Executive Officer (CEO)", "President", "Vice President",
            "Chief Financial Officer (CFO)", "Chief Operating Officer (COO)",
            "Managing Director"
        ]
        position = positions[int(position_choice) - 1]
        business_name = input("Business name: ").strip()
        while business_name == "":
            print("Business name cannot be empty.")
            business_name = input("Business name: ").strip()

        print("\n--- BUSINESS SECTOR ---")
        print("1. Primary")
        print("2. Secondary")
        print("3. Tertiary")
        print("4. Quaternary")
        print("5. Quinary")
        sector_choice = input("Choose business sector: ").strip()

        while sector_choice not in ["1", "2", "3", "4", "5"]:
            print("Invalid choice. Please select from 1 to 5.")
            sector_choice = input("Choose business sector: ").strip()

        sector_options = {
            "1": ("Primary", ["Agriculture", "Forestry", "Fishing", "Livestock", "Mining"]),
            "2": ("Secondary", ["Manufacturing", "Construction", "Food processing",
                                "Textile production", "Industrial production"]),
            "3": ("Tertiary", ["Retail", "Transportation", "Tourism", "Banking",
                               "Healthcare", "Education"]),
            "4": ("Quaternary", ["Information technology", "Research and development",
                                 "Data analytics", "Telecommunications", "Scientific services"]),
            "5": ("Quinary", ["Government leadership", "Executive management",
                              "Senior policymaking", "High-level administration",
                              "International organizations"])
        }

        sector_name, business_types = sector_options[sector_choice]
        print("\nBusiness types under", sector_name + ":")
        for business in business_types:
            print("-", business)
        print("- Others / Unlisted business type")
        business_type = input("Enter your business type: ").strip()
        while business_type == "":
            print("Business type cannot be empty.")
            business_type = input("Enter your business type: ").strip()

        sector_adjustments = {
            "1": 0.005, "2": 0.0075, "3": 0.01, "4": 0.0125, "5": 0.015
        }
        sector_adjustment = sector_adjustments[sector_choice]

        print("\nBusiness Classification:")
        print("1. Public")
        print("2. Private")
        classification_choice = input("Choose classification: ").strip()
        while classification_choice not in ["1", "2"]:
            print("Invalid choice. Please select 1 or 2.")
            classification_choice = input("Choose classification: ").strip()

        if classification_choice == "1":
            classification = "Public"
            classification_adjustment = 0.0075
        else:
            classification = "Private"
            classification_adjustment = 0.015

        revenue = get_number("Annual revenue (PHP): ")
        employees = get_number("Number of employees: ", int)
        salary = get_number("Average annual salary per employee (PHP): ")
        operating = input("Is the business currently operating? (yes/no): ").strip().lower()

        if revenue < 2500000:
            revenue_bracket = "PHP 1M to below PHP 2.5M"
            revenue_adjustment = 0.0
        elif revenue < 7500000:
            revenue_bracket = "PHP 2.5M to below PHP 7.5M"
            revenue_adjustment = -0.0025
        elif revenue < 15000000:
            revenue_bracket = "PHP 7.5M to below PHP 15M"
            revenue_adjustment = -0.005
        elif revenue < 45000000:
            revenue_bracket = "PHP 15M to below PHP 45M"
            revenue_adjustment = -0.0075
        elif revenue < 75000000:
            revenue_bracket = "PHP 45M to below PHP 75M"
            revenue_adjustment = -0.01
        elif revenue <= 100000000:
            revenue_bracket = "PHP 75M to PHP 100M"
            revenue_adjustment = -0.0125
        else:
            revenue_bracket = "Above PHP 100M"
            revenue_adjustment = -0.015

        print("\n--- ELIGIBILITY ASSESSMENT ---")
        print("Applicant:", name)
        print("Corporate position:", position)
        print("Business:", business_name)
        print("Annual revenue:", "PHP", format(revenue, ",.2f"))
        print("Annual revenue bracket:", revenue_bracket if revenue >= 1000000 else "Below minimum")

        eligible = True
        if age < 18:
            print("Not qualified: applicant must be at least 18 years old.")
            eligible = False
        if revenue < 1000000:
            print("Not qualified: annual revenue must be at least PHP 1,000,000.")
            eligible = False
        if employees < 0 or salary < 0 or revenue < 0:
            print("Invalid employee, salary, or revenue information.")
            eligible = False
        if operating != "yes":
            print("Not qualified: business must be operational.")
            eligible = False

        if not eligible:
            print("\nAPPLICATION DENIED.")
            pause()
            return

        if 18 <= age <= 21:
            age_adjustment = 0.0025
        elif age <= 28:
            age_adjustment = 0.005
        elif age <= 35:
            age_adjustment = 0.0075
        elif age <= 42:
            age_adjustment = 0.01
        elif age <= 49:
            age_adjustment = 0.0125
        elif age <= 65:
            age_adjustment = 0.015
        else:
            age_adjustment = 0.02

        if employees < 20:
            employee_adjustment = 0.0
        elif employees < 50:
            employee_adjustment = 0.0025
        elif employees < 100:
            employee_adjustment = 0.005
        elif employees < 300:
            employee_adjustment = 0.0075
        elif employees < 650:
            employee_adjustment = 0.01
        elif employees < 1000:
            employee_adjustment = 0.0125
        elif employees < 2500:
            employee_adjustment = 0.015
        elif employees < 5000:
            employee_adjustment = 0.0175
        elif employees < 8500:
            employee_adjustment = 0.02
        elif employees < 12000:
            employee_adjustment = 0.0225
        elif employees <= 15000:
            employee_adjustment = 0.025
        else:
            employee_adjustment = 0.03

        monthly_salary = salary / 12
        if monthly_salary < 15000:
            salary_adjustment = 0.0
        elif monthly_salary < 25000:
            salary_adjustment = 0.0025
        elif monthly_salary < 45000:
            salary_adjustment = 0.005
        elif monthly_salary < 75000:
            salary_adjustment = 0.0075
        elif monthly_salary < 100000:
            salary_adjustment = 0.01
        elif monthly_salary < 150000:
            salary_adjustment = 0.015
        elif monthly_salary < 200000:
            salary_adjustment = 0.02
        else:
            salary_adjustment = 0.025

        annual_rate = (0.08 + age_adjustment + sector_adjustment
                       + classification_adjustment + employee_adjustment
                       + salary_adjustment + revenue_adjustment)

        print("\nAPPLICATION APPROVED!")
        print("Your applicant account has been created.")
        print("\n--- INTEREST RATE ASSESSMENT ---")
        print("Base annual interest: 8.00%")
        print("Annual revenue bracket:", revenue_bracket)
        print("Revenue interest discount:",
              format(abs(revenue_adjustment) * 100, ".2f") + "%")
        print("Age adjustment:", format(age_adjustment * 100, ".2f") + "%")
        print("Sector adjustment:", format(sector_adjustment * 100, ".2f") + "%")
        print("Business classification adjustment:",
              format(classification_adjustment * 100, ".2f") + "%")
        print("Employee count adjustment:",
              format(employee_adjustment * 100, ".2f") + "%")
        print("Average monthly salary: PHP", format(monthly_salary, ",.2f"))
        print("Salary adjustment:", format(salary_adjustment * 100, ".2f") + "%")
        print("Final annual interest rate:", format(annual_rate * 100, ".2f") + "%")

    account_number = "LN-" + name.replace(" ", "").upper()[:4] + str(age)
    if business_name != "":
        account_number += str(int(revenue) % 1000)
    print("Account number:", account_number)

    print("\n--- LOAN CONFIGURATION ---")
    loan_amount = get_number("Enter desired loan amount (PHP): ")
    if applicant_type == "1":
        while loan_amount <= 0 or loan_amount > 1000000:
            print("Natural Person loans must be above PHP 0 and cannot exceed PHP 1,000,000.")
            loan_amount = get_number("Enter desired loan amount (PHP): ")
    else:
        while loan_amount < 100000:
            print("Juridical Person loans must be at least PHP 100,000.")
            loan_amount = get_number("Enter desired loan amount (PHP): ")

    print("\nLoan duration:")
    print("1. Months")
    print("2. Years")
    duration_choice = input("Choose duration type: ").strip()

    while duration_choice not in ["1", "2"]:
        print("Invalid duration choice. Please select 1 or 2.")
        duration_choice = input("Choose duration type: ").strip()

    if duration_choice == "1":
        duration_months = get_number("Enter number of months: ", int)
    else:
        duration_years = get_number("Enter number of years (whole or half years): ")
        duration_months = int(duration_years * 12) if duration_years > 0 else 0

    while duration_months <= 0 or duration_months % 6 != 0:
        suggested_months = max(6, int((duration_months + 3) // 6) * 6)
        print("Invalid duration. Please use whole years or half-years only.")
        print("Suggested duration:", suggested_months, "months.")
        duration_months = get_number("Enter number of months (multiple of 6): ", int)

    print("\nRepayment type:")
    print("1. Installment")
    print("2. Balloon payment")
    payment_type = input("Choose repayment type: ").strip()

    while payment_type not in ["1", "2"]:
        print("Invalid repayment type. Please select 1 or 2.")
        payment_type = input("Choose repayment type: ").strip()

    duration_years = duration_months / 12
    total_interest = 0

    if payment_type == "1":
        remaining_months = duration_months
        completed_years = 0
        current_rate = annual_rate

        while remaining_months >= 12:
            if completed_years >= 1 and completed_years < 5:
                current_rate = current_rate * 0.90
            total_interest += loan_amount * current_rate
            remaining_months -= 12
            completed_years += 1

        if remaining_months == 6:
            if completed_years >= 1:
                half_year_rate = current_rate * 0.925
            else:
                half_year_rate = current_rate * 0.925
            total_interest += loan_amount * half_year_rate * 0.5
    else:
        total_interest = loan_amount * annual_rate * duration_years

    interest_limit = loan_amount * 0.45
    if total_interest > interest_limit:
        total_interest = interest_limit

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
    if applicant_type == "1":
        print("Applicant type: Natural Person")
        print("Loan purpose:", purpose_name)
    else:
        print("Applicant type: Juridical Person")
        print("Corporate position:", position)
        print("Business:", business_name)
        print("Business type:", business_type)
        print("Business sector:", sector_name)
        print("Business classification:", classification)
        print("Annual revenue: PHP", format(revenue, ",.2f"))
        print("Employees:", employees)
        print("Average annual salary: PHP", format(salary, ",.2f"))
        print("Average monthly salary: PHP", format(monthly_salary, ",.2f"))
        print("Estimated annual payroll: PHP", format(employees * salary, ",.2f"))

    print("Account number:", account_number)
    print("Loan amount: PHP", format(loan_amount, ",.2f"))
    print("Duration:", duration_months, "months")
    print("Repayment type:", repayment_name)
    print("Original annual interest rate:", format(annual_rate * 100, ".2f") + "%")
    if payment_type == "1":
        print("Installment duration discounts: 10% per additional full year,")
        print("7.5% for an additional half-year. Annual reductions stop after Year 5.")
    else:
        print("Balloon loans do not receive duration-based interest discounts.")
    print("Maximum accumulated interest: 45% of principal")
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
            paid = get_number("Enter payment amount (PHP): ")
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

    print("\nThank you for using the Loaning System.")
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
