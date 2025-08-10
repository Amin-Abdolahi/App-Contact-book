class ContactBook:

    def __init__(self):
        self.contact: dict = {}

    def add_contact(self, name: str, phone: str, email: str, address: str):
        if name not in self.contact:
            self.contact[name] = {
                "phone": phone,
                "email": email,
                "address": address
            }
        else:
            print("Contact already exists.")

    def view_contact(self):
        for name, details in self.contact.items():
            print(f"Name: {name}")
            for key, value in details.items():
                print(f"  {key.capitalize()}: {value}")
            print()

    def delete_contact(self, name: str):
        if name in self.contact:
            del self.contact[name]
        else:
            print("Contact not found.")

    def edit_contact(self, name: str , phone: str = None, email: str = None, address: str = None):
        if name in self.contact:
            if phone:
                self.contact[name]["phone"] = phone
            if email:
                self.contact[name]["email"] = email
            if address:
                self.contact[name]["address"] = address
        else:
            print("Contact not found.")

if __name__ == "__main__":
    contact_book = ContactBook()
    # contact_book.add_contact("Ali", "123-456-7890", "ali@example.com", "123 Main St")
    # contact_book.add_contact("Bob", "987-654-3210", "bob@example.com", "456 Elm St")
    # contact_book.view_contact()
    # contact_book.edit_contact("Ali", email="ali_new@example.com")
    # contact_book.view_contact()
    # contact_book.delete_contact("Bob")
    # contact_book.view_contact()

    while True:
        action = input("Choose an action: 1/add, 2/view, 3/edit, 4/delete, or q/quit: ").strip().lower()
        if action == "1" or action == "add":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")
            address = input("Enter address: ")
            contact_book.add_contact(name, phone, email, address)
            contact_book.view_contact()
        elif action == "2" or action == "view":
            print("\nViewing all contacts:")
            contact_book.view_contact()
        elif action == "3" or action == "edit":
            name = input("Enter name of the contact to edit: ")
            email = input("Enter new email (leave blank to keep current): ")
            contact_book.edit_contact(name, email=email)
            contact_book.view_contact()
        elif action == "4" or action == "delete":
            name = input("Enter name of the contact to delete: ")
            contact_book.delete_contact(name)
            print("Contact deleted.")
        elif action == "q" or action == "quit":
            print("Exiting the contact book.")
            break
        else:
            print("Invalid action. Please try again.")