# Starting file for LAB 9
# Include your course number, student first and last name, and date in the comment header

def main():
    print("Account Validation Program")
    print()

    full_name = get_full_name()
    password = get_password()
    email = get_email()
    phone = get_phone_number()
    print()

    first_name = get_first_name(full_name)
    formatted_phone = format_phone_number(phone)

    print(f"Hi {first_name}, thanks for creating an account.")
    print(f"We'll text your confirmation code to this number: {formatted_phone}")
    print("\nThank you for using the Account Validation Program. Goodbye!")


def get_full_name():
    while True:
        name = input("Enter full name:          ")
        if " " in name:
            return name
        else:
            print("You must enter your full name.")


def get_first_name(full_name):
    index1 = full_name.find(" ")
    first_name = full_name[:index1]
    return first_name


def get_password():
    while True:
        digit = False
        cap_letter = False
        password = input("Enter password:           ")
        for char in password:
            if char.isdigit():
                digit = True
            elif char.isupper():
                cap_letter = True
        if digit == False or cap_letter == False or len(password) < 8:
            print("Password must be 8 characters or more \n"
                  "with at least one digit and one uppercase letter.")
        else:
            return password


def get_email():
    while True:
        email = input("Enter email address:      ")
        if "@" in email and email.endswith(".com"):
            return email
        else:
            print("Please enter a valid email address.")


def get_phone_number():
    while True:
        phone = input("Enter phone number:       ")
        for char in [" ", "-", "(", ")", "."]:
            phone = phone.replace(char, "")
        
        if len(phone) == 10 and phone.isdigit():
            return phone
        else:
            print("Please enter a 10-digit phone number.")


def format_phone_number(phone):
    return f"{phone[:3]}.{phone[3:6]}.{phone[6:]}"


if __name__ == "__main__":
    main()