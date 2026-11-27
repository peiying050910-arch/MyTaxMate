# ==========================================
# MYTAXMATE - FUNCTIONS
# Malaysian Tax Input System
# Year of Assessment 2026
# ==========================================

import pandas as pd
import os

def register_user():

    print("\n===== NEW USER REGISTRATION =====")

    user_id = input("Enter User ID: ")

    ic_number = input("Enter your 12-digit IC Number: ")

    # Validate IC number
    if len(ic_number) != 12 or not ic_number.isdigit():
        print("Invalid IC Number. Please enter 12 digits.")
        return

    # Check whether CSV file exists
    if os.path.exists("users.csv"):

        users = pd.read_csv("users.csv", dtype=str)

    else:
        users = pd.DataFrame(columns=["User ID", "IC Number"])

    # Check duplicate User ID
    if user_id in users["User ID"].values:
        print("User ID already exists!")
        return

    # Save new user
    new_user = pd.DataFrame([{
        "User ID": user_id,
        "IC Number": ic_number
    }])

    users = pd.concat([users, new_user], ignore_index=True)

    users.to_csv("users.csv", index=False)

    print("Registration successful!")

def login_user():

    print("\n===== USER LOGIN =====")

    user_id = input("Enter User ID: ")
    password = input("Enter Password (last 4 digits of IC): ")

    # Check whether users.csv exists
    if not os.path.exists("users.csv"):
        print("No registered users found.")
        return None

    # Read user records
    users = pd.read_csv("users.csv", dtype=str)

    # Check login details
    for index, user in users.iterrows():

        if user["User ID"] == user_id:

            if user["IC Number"][-4:] == password:

                print("Login successful!")
                print("Welcome,", user_id)

                return user_id

            else:
                print("Incorrect password.")
                return None

    print("User ID not found.")
    return None


# ==========================================
# INCOME TAX CALCULATION
# Year of Assessment 2026
# ==========================================

def calculate_chargeable_income(annual_income, total_relief):

    chargeable_income = annual_income - total_relief

    if chargeable_income < 0:
        chargeable_income = 0

    return chargeable_income


def calculate_tax_before_rebate(chargeable_income):

    tax = 0

    tax_brackets = [
        (5000, 0.00),
        (20000, 0.01),
        (35000, 0.03),
        (50000, 0.06),
        (70000, 0.11),
        (100000, 0.19),
        (400000, 0.25),
        (600000, 0.26),
        (2000000, 0.28),
        (float("inf"), 0.30)
    ]

    previous_limit = 0

    for upper_limit, rate in tax_brackets:

        if chargeable_income > previous_limit:

            taxable_amount = min(chargeable_income, upper_limit) - previous_limit

            tax = tax + (taxable_amount * rate)

            previous_limit = upper_limit

        else:
            break

    return tax


def calculate_tax_rebate(chargeable_income, tax_before_rebate):

    if chargeable_income <= 35000:

        rebate = min(400, tax_before_rebate)

    else:
        rebate = 0

    return rebate


def calculate_final_tax(tax_before_rebate, rebate):

    final_tax = tax_before_rebate - rebate

    return max(0, final_tax)


def calculate_tax_for_user(user_id):

    print("\n===== INCOME TAX CALCULATION =====")

    try:
        annual_income = float(input("Enter Annual Income (RM): "))
        total_relief = float(input("Enter Total Eligible Tax Relief (RM): "))

        test_case_id = input(
             "Enter Test Case ID (leave blank for normal calculation): "
        ).strip().upper()

        if annual_income < 0 or total_relief < 0:
            print("Income and tax relief cannot be negative.")
            return

        # Calculate chargeable income
        chargeable_income = calculate_chargeable_income(
            annual_income, total_relief
        )

        # Calculate tax before rebate
        tax_before_rebate = calculate_tax_before_rebate(
            chargeable_income
        )

        # Calculate tax rebate
        rebate = calculate_tax_rebate(
            chargeable_income, tax_before_rebate
        )

        # Calculate final tax
        final_tax = calculate_final_tax(
            tax_before_rebate, rebate
        )


        # Save tax calculation into CSV
        new_record = pd.DataFrame([{
            "User ID": str(user_id),
            "Test Case ID": test_case_id,
            "Year of Assessment": 2026,
            "Annual Income": annual_income,
            "Total Tax Relief": total_relief,
            "Chargeable Income": chargeable_income,
            "Tax Before Rebate": tax_before_rebate,
            "Tax Rebate": rebate,
            "Final Tax Payable": final_tax
        }])

        # Read existing records and add the new record
        if os.path.exists("tax_records.csv"):
            records = pd.read_csv("tax_records.csv")
            records = pd.concat(
                [records, new_record],
                ignore_index=True
            )
        else:
            records = new_record

        # Save records
        records.to_csv("tax_records.csv", index=False)

        print("Tax record saved successfully!")

        # Display tax results
        print("\n========== TAX SUMMARY ==========")
        print(f"User ID: {user_id}")
        print(f"Annual Income: RM{annual_income:,.2f}")
        print(f"Total Tax Relief: RM{total_relief:,.2f}")
        print(f"Chargeable Income: RM{chargeable_income:,.2f}")
        print(f"Tax Before Rebate: RM{tax_before_rebate:,.2f}")
        print(f"Tax Rebate: RM{rebate:,.2f}")
        print(f"Final Tax Payable: RM{final_tax:,.2f}")
        print("=================================")

    except ValueError:
        print("Invalid input. Please enter numbers only.")

def view_tax_records(user_id):

    # Check whether tax_records.csv exists
    if not os.path.exists("tax_records.csv"):
        print("No tax records found.")
        return

    # Read tax records
    records = pd.read_csv("tax_records.csv", dtype={"User ID": str})

    # Filter records for the logged-in user
    user_records = records[records["User ID"] == str(user_id)]

    # Display previous records
    if user_records.empty:
        print("You have no previous tax records.")
    else:
        print("\n========== PREVIOUS TAX RECORDS ==========")
        print(user_records.to_string(index=False))
        print("==========================================")


