import sys
'''
Написати консольного бота помічника, який розпізнаватиме команди, що вводяться з клавіатури, та буде відповідати відповідно до введеної команди
''' 
def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower() 
    elements = [element.strip().lower() for element in args] 
    return cmd, *elements

def add_contact(args, contacts): 
    if len(args) < 2:
        return "Please provide contact name and phone" 
    else: 
        name, phone = args
        contacts[name] = phone
        return "Contact added."

def change_contact(args, contacts):
    if len(args) < 2:
        return "Please provide contact name and phone" 
    else: 
        name, phone = args
        contacts[name] = phone
        return "Contact changed."

def show_phone(args, contacts):
    if len(args) < 1:
        return "Please provide contact phone" 
    else: 
        name = args[0] 
        age = contacts.get(name)
        if age:
            return f"{age}" 
        else: 
            return "Contact not faund."

def show_all(contacts):  
    if contacts:
        return f"{contacts}" 
    else: 
        return "Contacts is empty."  

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input) 

        if command in ["close", "exit"]:
            print("Good bye!")
            sys.exit()
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()