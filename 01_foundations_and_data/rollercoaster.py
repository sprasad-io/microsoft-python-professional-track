def welcome_message():
    print("Welcome to the rollercoaster!")


def get_height():
    return int(input("Please enter your height in cm: "))


def get_age_and_photo():
    age = int(input("Please enter your age: "))
    wants_photo = input("Do you want a photo taken? Y or N: ")
    return age, wants_photo


def calculate_bill(age, wants_photo):
    if age < 12:
        bill = 5
        ticket_type = "Child tickets are $5."
    elif age <= 18:
        bill = 7
        ticket_type = "Youth tickets are $7."
    elif 45 <= age <= 55:
        bill = 0
        ticket_type = "Senior tickets are free."
    else:
        bill = 12
        ticket_type = "Adult tickets are $12."

    if wants_photo.upper() == "Y":
        bill += 3

    return ticket_type, bill


def print_result(ticket_type, bill):
    print(ticket_type)
    print(f"Your final bill is ${bill}.")


welcome_message()
height = get_height()

if height < 120:
    print("Sorry, you are not tall enough to ride the rollercoaster.")
else:
    age, wants_photo = get_age_and_photo()
    ticket_type, bill = calculate_bill(age, wants_photo)
    print_result(ticket_type, bill)
