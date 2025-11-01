import sys
import re

def read_int(prompt, allow_zero=False):
    while True:
        val = input(prompt).strip()
        if val == "":
            print("Please enter a value.")
            continue
        try:
            n = int(val)
            if n < 0 or (not allow_zero and n == 0):
                print("Enter a positive integer.")
                continue
            return n
        except ValueError:
            print("That is not a valid integer. Try again.")

def read_optional(prompt):
    s = input(prompt).strip()
    return s if s != "" else None

def validate_dob(dob):
    if dob is None:
        return None
    # Simple YYYY-MM-DD check
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", dob):
        return dob
    print("DOB not in YYYY-MM-DD format — saved as None.")
    return None

def initial_phonebook():
    print("=== Create initial phonebook ===")
    rows = read_int("Please enter initial number of contacts: ")
    phone_book = []

    for i in range(rows):
        print(f"\nEnter contact {i + 1} details (press Enter to leave optional fields blank):")
        # Name (mandatory)
        while True:
            name = input("Enter name*: ").strip()
            if name == "":
                print("Name is mandatory. Please enter a name.")
            else:
                break

        # Number (mandatory but allow numeric string like leading zeros)
        while True:
            number_str = input("Enter number* (digits only): ").strip()
            if number_str == "":
                print("Number is mandatory. Please enter a number.")
                continue
            if not number_str.isdigit():
                print("Number must contain digits only. Try again.")
                continue
            number = int(number_str)
            break

        # Email (optional)
        email = read_optional("Enter email: ")

        # DOB (optional, simple format validation)
        dob = validate_dob(read_optional("Enter date of birth (YYYY-MM-DD): "))

        # Category (optional)
        category = read_optional("Enter category (Family/Friends/Work/Others): ")

        phone_book.append([name, number, email, dob, category])

    print("\nInitial phonebook created successfully!\n")
    for idx, contact in enumerate(phone_book, start=1):
        print(f"{idx}. {contact}")
    return phone_book

def menu():
    
    print("*********************************************************")

    print("\t\t\tSMARTPHONE DICRECTORY", flush=False)
    print("**************************************************")
    print("\tYou can now preform the following operations on this phonebook\n")

    print("1. Add new contact")
    print("2. Remove an existing contact")
    print("3. Delete all contacts")
    print("4. Search for a contact")
    print("1. Exit Phonebook")

    choice = int(input("Enter your choice: "))

    return choice

def add_contact(pb):
    # Build a contact with the same fields used elsewhere: [name, number, email, dob, category]
    dip = []

    # Name (mandatory)
    while True:
        name = input("Enter name*: ").strip()
        if name == "":
            print("Name is mandatory. Please enter a name.")
        else:
            dip.append(name)
            break

    # Number (mandatory, digits only)
    while True:
        number_str = input("Enter number* (digits only): ").strip()
        if number_str == "":
            print("Number is mandatory. Please enter a number.")
            continue
        if not number_str.isdigit():
            print("Number must contain digits only. Try again.")
            continue
        dip.append(int(number_str))
        break

    # Email (optional)
    email = read_optional("Enter email: ")
    # DOB (optional, simple format validation)
    dob = validate_dob(read_optional("Enter date of birth (YYYY-MM-DD): "))
    # Category (optional)
    category = read_optional("Enter category (Family/Friends/Work/Others): ")

    dip.extend([email, dob, category])
    pb.append(dip)
    return pb

def remove_existing(pb):
    query = str(input("Enter the name of the contact to be removed:")).strip()
    if query == "":
        print("No name entered. Nothing removed.")
        return pb

    # Remove all contacts whose name matches the query (case-sensitive)
    original_len = len(pb)
    pb = [contact for contact in pb if contact[0] != query]
    removed_count = original_len - len(pb)

    if removed_count > 0:
        print(f"Removed {removed_count} contact(s).")
    else:
        print("No matching contact found.")

    return pb

def delete_all(pb):
    pb.clear()
    print("All contacts deleted.")
    return pb

def search_existing(pb):
    query = input("Enter name or number to search: ").strip()
    if query == "":
        print("No query entered.")
        return []

    # Case-insensitive name match or exact number match
    results = []
    for contact in pb:
        name, number = contact[0], contact[1]
        if query.lower() in str(name).lower() or query == str(number):
            results.append(contact)

    if results:
        print(f"Found {len(results)} contact(s):")
        for idx, contact in enumerate(results, start=1):
            print(f"{idx}. {contact}")
    else:
        print("No matching contacts found.")

    return results

    choice int(input("Enter search criterian\n\n\n 1. Name\n 2. Number\n3.
     


 
        
            

