#Gregory Mertens
#10/15/2025
#A program to create a dictionary of names and birth dates.
#This program has not been copied from anyone or any other source.
from datetime import datetime
birthday_list = {}


#Def to print current dict for birthdays
def print_list():
     for key, value in birthday_list.items():
             print(f"{key}: {value}")
             input("Press enter to continue.")

             
#Def to add birthday to the dict.
def add_birthday():
    entry = input("Enter name and birthday separated by a comma in format MM/DD/YYYY.")
    try:
        name, birthday = entry.split(",")
        birthday_list[name.strip()] = birthday.strip()
        print(f"Added: {name} with birthday {birthday}")
        input("Press enter to continue.")
    except ValueError:
        print("Invalid entry. Please use format : Name, MM/DD/YYYY")

#Def to lookup birthday in dict.      
def birthday_lookup():
    lookup_name = input("Please enter name of birthday to search").strip()

    if lookup_name in birthday_list:
        print (f"{lookup_name}'s birthday is {birthday_list[lookup_name]}")
        input("Press enter to continue.")
    else:
        print(f"No birthday found for {lookup_name}")
        input("Press enter to continue.")

#Def to change birthday in dict.        
def birthday_change():
    edit_birthday = input("Please enter name to change birthday")
    if edit_birthday in birthday_list:
        print(f"Birthday for {edit_birthday}: {birthday_list[edit_birthday]}")
        new_birthday = input("Enter new birthday(MM/DD/YYYY): ").strip()
        birthday_list[edit_birthday] = new_birthday
        print(f"Updated: {edit_birthday}'s birthday is now {new_birthday}")
        input("Press enter to continue.")
    else:
        print(f"No birthday found for {edit_birthday}")
        input("Press enter to continue.")

#Def to delete birthday from dict.
def delete_birthday():
    delete_birthday = input("Please enter name to remove:".strip())
    if delete_birthday in birthday_list:
        deleted_birthday = birthday_list.pop(delete_birthday)
        print(f"Deleted '{delete_birthday}': {deleted_birthday}")
        input("Press enter to continue.")

#Def to calculate age of name in dict.
def calc_age():
    name = input("Please enter name to display current age: ")
    match_name = next((key for key in birthday_list if key.lower() == name.lower()), None)
    if match_name:
        birthday_str = birthday_list[match_name]
        try:
            birth_date = datetime.strptime(birthday_str, "%m/%d/%Y")
            today = datetime.today()#Collects todays date to calcuate age
            age = today.year - birth_date.year#Calculate age of name by subtracting current year from birth year.

            if (today.month, today.day) < (birth_date.month, birth_date.day):
                age -= 1

            print(f"{name} is {age} years old.")
            input("Press enter to continue.")
        except ValueError:
            print("Invalid date, please use MM/DD/YYYY")
            input("Press enter to continue.")
    else:
        print(f"Birthday not found for {name}")
        input("Press enter to continue.")

#Def to export dict to file
def export_birthdays():
    with open("birthdays.txt", "w") as file:
        for name, birthday in birthday_list.items():
            file.write(f"{name}: {birthday}\n")
while True:
    try:
        print("Please make a selection.")

        options = [
            "1:Display list of birthdays",
            "2:Add a birthday.",
            "3:Lookup a birthday.",
            "4:Change a birthday.",
            "5:Delete a birthday.",
            "6:Display age of person.",
            "7:Save list of birthdays to file.",
            "8:Quit"
        ]
        for option in options:
            print(option)
        choice = input("Enter your selection:").strip()
        if choice == "1":
            print_list()

        elif choice == "2":
            add_birthday()

        elif choice == "3":
            birthday_lookup()

        elif choice == "4":
            birthday_change()
        

        elif choice == "5":
            delete_birthday()
            
        
        elif choice == "6":
            calc_age() 

        elif choice == "7":
            export_birthdays()

        elif choice == "8":
            print("Goodbye!")
            break

#Returns error if invalid entry is entered.       
    except ValueError:
        print("Invalid entry. Please make a selection.")       
    

    


