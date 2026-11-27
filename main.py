# ==========================================
# MYTAXMATE
# Malaysian Tax Input System
# Year of Assessment 2026
# ==========================================

import functions as f


def user_dashboard(user_id):

    while True:

        print("\n========== MYTAXMATE DASHBOARD ==========")
        print("Welcome,", user_id)
        print("1. Calculate Income Tax")
        print("2. View Previous Tax Records")
        print("3. Logout")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            f.calculate_tax_for_user(user_id)

        elif choice == "2":
            f.view_tax_records(user_id)

        elif choice == "3":
            print("You have successfully logged out.")
            break

        else:
            print("Invalid choice. Please try again.")

def main():

    print("=" * 45)
    print("          WELCOME TO MYTAXMATE")
    print("       MALAYSIAN TAX INPUT SYSTEM")
    print("          YEAR OF ASSESSMENT 2026")
    print("=" * 45)

    while True:

        print("\n===== MAIN MENU =====")
        print("1. Register New Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            f.register_user()

        elif choice == "2":

            user = f.login_user()

            if user is not None:
                user_dashboard(user)

        elif choice == "3":
            print("Thank you for using MyTaxMate!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()