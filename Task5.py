# Contact Management System

contacts = {}  # Dictionary to store contact information

def add_contact():
    name = input("Enter Name: ").title()
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contacts[name] = {
        "Phone": phone,
        "Email": email,
        "Address": address
    }
    print(f"\n✅ Contact '{name}' added successfully!\n")


def view_contacts():
    if contacts:
        print("\n📋 Contact List:")
        for name, details in contacts.items():
            print(f"Name: {name}, Phone: {details['Phone']}")
    else:
        print("\n❌ No contacts available.\n")


def search_contact():
    search = input("Enter name or phone number to search: ").title()
    found = False

    for name, details in contacts.items():
        if search == name or search == details["Phone"]:
            print("\n🔎 Contact Found:")
            print(f"Name: {name}")
            print(f"Phone: {details['Phone']}")
            print(f"Email: {details['Email']}")
            print(f"Address: {details['Address']}\n")
            found = True
            break

    if not found:
        print("\n❌ Contact not found.\n")


def update_contact():
    name = input("Enter the name of the contact to update: ").title()
    if name in contacts:
        print("\nEnter new details (leave blank to keep current):")
        phone = input(f"New Phone ({contacts[name]['Phone']}): ") or contacts[name]['Phone']
        email = input(f"New Email ({contacts[name]['Email']}): ") or contacts[name]['Email']
        address = input(f"New Address ({contacts[name]['Address']}): ") or contacts[name]['Address']

        contacts[name] = {
            "Phone": phone,
            "Email": email,
            "Address": address
        }
        print(f"\n✅ Contact '{name}' updated successfully!\n")
    else:
        print("\n❌ Contact not found.\n")


def delete_contact():
    name = input("Enter the name of the contact to delete: ").title()
    if name in contacts:
        del contacts[name]
        print(f"\n🗑️ Contact '{name}' deleted successfully!\n")
    else:
        print("\n❌ Contact not found.\n")


def menu():
    while True:
        print("====== 📞 Contact Management System ======")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            print("\n👋 Exiting Contact Management System. Goodbye!")
            break
        else:
            print("\n⚠️ Invalid choice! Please try again.\n")


# Run the program
menu()
