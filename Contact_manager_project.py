# Contact manager with functions
 
def display_contacts(contacts):
    print("===== Contact List =====")
    for name in contacts:
        print(f"{name}: {contacts[name]}")
 
def find_contact(contacts, search_name):
    if search_name in contacts:
        return contacts[search_name]
    else:
        return None
 
def call_contact(name, phone_number):
    if phone_number is not None:
        print(f"Calling {name} at {phone_number}...")
        return True
    else:
        print("Contact not found.")
        return False
 
# Main program
contacts = {
    "Mom": "555-0123",
    "Dad": "555-0124",
    "Best Friend": "555-0125",
    "Pizza Place": "555-7777"
}
 
contact_count = len(contacts)
call_count = 0
 
display_contacts(contacts)
print(f"\nYou have {contact_count} contacts.")
 
search_name = input("\nWho do you want to call? ")
 
while search_name != "quit":
    phone_number = find_contact(contacts, search_name)
    call_made = call_contact(search_name, phone_number)
    if call_made:
        call_count = call_count + 1
    search_name = input("\nWho do you want to call? ")
 
print(f"\nYou made {call_count} calls. Goodbye!")
